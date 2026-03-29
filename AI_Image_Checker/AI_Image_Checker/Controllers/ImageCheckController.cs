using Microsoft.AspNetCore.Mvc;
using System.Net.Http.Headers;
using System.Text.Json;
using AI_Image_Checker.Models;

namespace AI_Image_Checker.Controllers
{
    public class ImageCheckController : Controller
    {
        private readonly IHttpClientFactory _httpClientFactory;

        public ImageCheckController(IHttpClientFactory httpClientFactory)
        {
            _httpClientFactory = httpClientFactory;
        }

        [HttpGet]
        public IActionResult Index()
        {
            return View();
        }

        [HttpPost]
        public async Task<IActionResult> Analyze(IFormFile imageFile, string imageType)
        {
            // 1. Validate image
            if (imageFile == null || imageFile.Length == 0)
            {
                ViewBag.Error = "No image selected";
                return View("Result");
            }

            // 2. Validate category
            if (string.IsNullOrWhiteSpace(imageType))
            {
                ViewBag.Error = "Image category is required";
                return View("Result");
            }

            var client = _httpClientFactory.CreateClient();

            using var content = new MultipartFormDataContent();

            using var stream = imageFile.OpenReadStream();
            var fileContent = new StreamContent(stream);
            fileContent.Headers.ContentType =
                new MediaTypeHeaderValue(imageFile.ContentType);

            // 3. Send correct keys to FastAPI
            content.Add(fileContent, "image", imageFile.FileName);
            content.Add(new StringContent(imageType), "image_type");

            // 4. Call FastAPI
            var response = await client.PostAsync(
                "http://127.0.0.1:8000/analyze",
                content
            );

            var raw = await response.Content.ReadAsStringAsync();
            ViewBag.Raw = raw;

            // 5. Validate response
            if (!response.IsSuccessStatusCode || !raw.TrimStart().StartsWith("{"))
            {
                ViewBag.Error = "FastAPI error or invalid JSON response";
                return View("Result");
            }

            // 6. Deserialize
            var result = JsonSerializer.Deserialize<ImageClassificationResult>(
                raw,
                new JsonSerializerOptions
                {
                    PropertyNameCaseInsensitive = true
                }
            );

            if (result == null)
            {
                ViewBag.Error = "Unable to parse AI response";
                return View("Result");
            }

            // 7. Save selected category for View
            ViewBag.SelectedType = imageType;

            return View("Result", result);
        }
    }
}
