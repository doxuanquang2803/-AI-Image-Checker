namespace AI_Image_Checker.Models
{
    public class ImageClassificationResult
    {
        public bool success { get; set; }

        public string image_type { get; set; } = string.Empty;

        public string predicted_label { get; set; } = string.Empty;

        public double confidence { get; set; }
    }
}
