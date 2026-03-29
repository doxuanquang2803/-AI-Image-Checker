using System.Collections.Generic;

namespace AI_Image_Checker.Models
{
    public class AiAnalysisResult
    {
        public double similarity_score { get; set; }

        public List<string> warnings { get; set; } = new();

        public string explanation { get; set; } = string.Empty;
    }
}
