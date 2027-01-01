# AI FOOTPRINT - Research Findings

## 1. Text Generation

- Workload: Text generation
- Model/System: Google Gemini Apps
- Energy consumption (Wh): 0.24
- Carbon emissions (gCO2e): 0.03
- Water consumption (mL): 0.26
- Measurement unit: Per median text prompt
- Source: https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference
- Publication date: August 21, 2025
- Evidence type: Provider-reported comprehensive methodology estimate
- Notes: Values represent Google's estimated environmental footprint of a median Gemini Apps text prompt. Not universal for all AI models

## 2. Image Generation

- Workload: Image generation
- Model/System: Not yet verified
- Energy consumption (Wh): Not available
- Carbon emissions (gCO2e): Not available
- Water consumption (mL): Not available
- Measurement unit: Per generated image (to be verified)
- Source: https://arxiv.org/abs/2508.15734
- Publication date: August 21, 2025
- Evidence type: Research paper
- Notes: Image-specific benchmark not yet verified.

## 3. Video Generation

- Workload: Text-to-video generation
- Source: https://arxiv.org/abs/2607.04553
- Evidence type: Experimental research
- Measurement unit: Wh per generated video
- Test configuration: 5-second output, 40 denoising steps

### Energy measurements

| Model | Energy (Wh) | Configuration |
|---|---:|---|
| LTX-2 | 9.1 | B2 GPU |
| HunyuanVideo-1.5 | 57.5 | 720p |
| Wan 2.1 | 113.9 | 720p |
| Wan 2.2 | 114.8 | 720p |

- Carbon emissions: Not available
- Water consumption: Not available

- Notes: Measurements are specific to the tested
  hardware and generation configuration. They
  should not be treated as universal values.


## 4. Model Training

- Workload: AI model training
- Model/System: GPT-3
- Energy consumption (Wh): 1287000000
- Carbon emissions (gCO2e): 552100000
- Water consumption (mL): Not available
- Measurement unit: Entire reported training run
- Source: https://www.gao.gov/assets/gao-25-107172.pdf
- Publication date: April 2025
- Evidence type: Government report reviewing reported estimates
- Notes: GPT-3 was released in June 2020.
  Energy and carbon figures are reported estimates.
  Water consumption was not available in the
  cited table. Values are not per query.

## 5. Research Limitations

- Missing information:
  Reliable energy, carbon and water measurements
  are not publicly available for every AI model.
  Image-generation measurements are particularly
  limited in our collected sources. Training water
  measurements are also incomplete.

- Estimates:
  Some environmental measurements are estimates
  rather than direct measurements. Energy and
  carbon values may vary depending on hardware,
  data center efficiency and electricity sources.

- Assumptions:
  Published measurements are used as reference
  values for our project. Different models,
  hardware configurations, workloads and
  measurement methods are not directly
  interchangeable. Missing values are recorded
  as Not available rather than invented.