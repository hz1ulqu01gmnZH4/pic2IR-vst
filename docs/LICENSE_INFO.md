# License Information for pic2IR-VST

This document provides comprehensive licensing information for the pic2IR-VST project and all its dependencies.

---

## 🎉 Major News: VST3 SDK is Now MIT Licensed!

**Date**: October 20, 2025
**Version**: VST3 SDK 3.8.0

Steinberg has released the VST3 SDK under the **MIT License**, replacing the previous GPL/proprietary dual-licensing model.

### What Changed:

**Before (VST3 SDK < 3.8.0)**:
- Required choosing between:
  - Proprietary Steinberg license (needed written permission)
  - GPL v3 (required open-sourcing entire plugin)

**Now (VST3 SDK 3.8.0+)**:
- ✅ **MIT License** - fully permissive!
- ✅ No permission needed from Steinberg
- ✅ Use in commercial products freely
- ✅ No requirement to open-source your code
- ✅ Modify and redistribute as needed

### Official Statement:

> "VST 3 SDK is under MIT license."
>
> "Code licensed under MIT license can be used, modified, and redistributed freely — including in commercial products — provided MIT license terms are followed."
>
> "Licensing under GPLv3 and the Steinberg proprietary license is no longer available."

**Source**: https://github.com/steinbergmedia/vst3sdk

---

## Core Plugin Dependencies

### 1. VST3 SDK ✅ MIT License

**License**: MIT License
**Version**: 3.8.0+
**Link**: https://github.com/steinbergmedia/vst3sdk

**Permissions**:
- ✅ Commercial use
- ✅ Modification
- ✅ Distribution
- ✅ Private use
- ✅ Patent grant

**Requirements**:
- Include original license text
- Include copyright notice

**Perfect for**: Both open-source and commercial projects

---

### 2. JUCE Framework ⚠️ Dual License

**License**: GPL v3 OR Commercial License
**Version**: 7.x
**Link**: https://juce.com/

**Option A: GPL v3** (Free)
- ✅ Free for open-source projects
- ❌ Requires your plugin to also be GPL v3
- ❌ Must provide source code to users
- Good for: Open-source projects

**Option B: Commercial License** (Paid)
- ✅ Can create closed-source plugins
- ✅ Can sell commercially
- ❌ Costs money (check JUCE website for pricing)
- Good for: Commercial products

**Alternative**: Use VST3 SDK directly without JUCE (more work, but fully MIT)

---

### 3. RTNeural ✅ MIT License

**License**: MIT License
**Link**: https://github.com/jatinchowdhury18/RTNeural

**Purpose**: Real-time neural network inference for audio

**Permissions**:
- ✅ Commercial use
- ✅ Modification
- ✅ Distribution
- ✅ Private use

**Perfect for**: Real-time audio neural networks

---

## Training Dependencies (Python)

### 1. PyTorch ✅ BSD-3-Clause License

**License**: BSD-3-Clause (permissive)
**Link**: https://pytorch.org/

**Permissions**:
- ✅ Commercial use
- ✅ Modification
- ✅ Distribution

**Note**: Trained models have no licensing restrictions

---

### 2. pyroomacoustics ✅ MIT License

**License**: MIT License
**Link**: https://github.com/LCAV/pyroomacoustics

**Purpose**: Room acoustics simulation for training data generation

**Permissions**:
- ✅ Commercial use
- ✅ Modification
- ✅ Distribution

**Perfect for**: Generating synthetic training data

---

## Datasets

### 1. SoundSpaces ⚠️ Research License

**License**: Facebook AI Research License + Matterport3D Academic License
**Link**: https://github.com/facebookresearch/sound-spaces

**Contents**: 55K RIRs + RGB-D images from 82 scanned homes

**Restrictions**:
- Requires Matterport3D academic license
- Typically for research/academic use
- Commercial use: Check license terms carefully

**Recommendation**:
- OK for research and model development
- For commercial products, consider training on custom data or verify license compliance

---

### 2. Real Acoustic Fields (RAF) ⚠️ Research License

**License**: Meta AI Research License
**Link**: https://github.com/facebookresearch/real-acoustic-fields

**Contents**: 86K real IRs + 11.4K images

**Restrictions**:
- Check Meta AI Research license terms
- Typically for research/academic use

**Recommendation**: Similar to SoundSpaces

---

### 3. GWA Dataset ⚠️ Academic License

**License**: Academic/Research use + 3D-FRONT License
**Link**: https://github.com/GAMMA-UMD/GWA

**Contents**: 2M+ IRs from 6.8K rooms

**Restrictions**:
- Academic/research use
- Requires 3D-FRONT license agreement
- Not cleared for commercial use without permission

---

### 4. OpenAIR ✅ Creative Commons

**License**: Various Creative Commons licenses (check individual IRs)
**Link**: https://www.openair.hosted.york.ac.uk/

**Contents**: 100+ real IRs from famous spaces

**Permissions**: Varies by IR, but generally permissive for research

---

## Licensing Strategies for Different Use Cases

### Strategy 1: Fully Open Source Project ✅

**Stack**:
- VST3 SDK (MIT)
- RTNeural (MIT)
- JUCE (GPL v3)
- Your code (GPL v3 or MIT)

**Result**: Fully open-source, free to use and distribute

**Trade-offs**:
- Must provide source code
- Users can modify and redistribute
- No commercial restrictions

---

### Strategy 2: Commercial Closed-Source Plugin ✅

**Stack**:
- VST3 SDK (MIT) ✅
- RTNeural (MIT) ✅
- JUCE Commercial License (Paid) OR
- Build UI yourself without JUCE (Free with VST3 SDK)

**Training Data**:
- Custom data generated with pyroomacoustics (MIT) ✅
- Or verify dataset licenses permit commercial use

**Result**: Fully commercial plugin, can sell without restrictions

**Costs**:
- JUCE Commercial License (if used)
- Server costs for training
- No VST3 licensing fees! (thanks to MIT license)

---

### Strategy 3: Research/Academic Project ✅

**Stack**:
- VST3 SDK (MIT)
- RTNeural (MIT)
- JUCE (GPL v3)
- Any dataset (SoundSpaces, RAF, GWA all OK)

**Result**: Perfect for research, publications, demos

**Trade-offs**:
- May not be cleared for commercial use (due to datasets)
- Check specific dataset licenses for publication rights

---

## Dataset License Summary for Commercial Use

| Dataset | Commercial Training | Commercial Deployment | Notes |
|---------|-------------------|---------------------|-------|
| **pyroomacoustics** (generated) | ✅ Yes | ✅ Yes | MIT license, generate your own |
| **SoundSpaces** | ⚠️ Check license | ⚠️ Check license | Academic license, verify terms |
| **RAF** | ⚠️ Check license | ⚠️ Check license | Meta Research license |
| **GWA** | ❌ Academic only | ⚠️ Unknown | Requires permission |
| **OpenAIR** | ⚠️ Varies by IR | ⚠️ Varies by IR | Check individual licenses |
| **Custom recorded** | ✅ Yes | ✅ Yes | You own it! |

---

## Recommendations

### For Maximum Freedom (Commercial Products):

1. **Use VST3 SDK directly** (MIT) - no licensing restrictions! 🎉
2. **Use RTNeural** (MIT) - free for commercial use
3. **Skip JUCE** (or pay for commercial license) - or build minimal UI with VST3 SDK
4. **Train on pyroomacoustics-generated data** (MIT) - fully permissive
5. **Or record your own IRs** - you own them completely

**Result**: Fully commercial product with no licensing fees or restrictions!

### For Research/Academic Projects:

1. **Use any stack** - VST3 (MIT) + JUCE (GPL) + RTNeural (MIT)
2. **Use any dataset** - SoundSpaces, RAF, GWA all fine for research
3. **Publish freely** - most licenses permit academic publications
4. **Share code** - GPL v3 encourages open science

**Result**: Maximum flexibility for research and publication

### For Open-Source Community Projects:

1. **VST3 SDK** (MIT)
2. **JUCE** (GPL v3)
3. **RTNeural** (MIT)
4. **License your code**: GPL v3 or MIT
5. **Datasets**: Use permissive ones or generate with pyroomacoustics

**Result**: Thriving open-source project anyone can contribute to

---

## Important Notes

### About Trained Models:

**Good News**: Machine learning models trained on data typically have no licensing restrictions beyond:
1. The dataset license terms (if restricted)
2. Your own choice of license for the model weights

**Example**: A model trained on pyroomacoustics-generated data (MIT) can be licensed however you want!

### About VST3 Trademark:

Even though VST3 SDK is MIT licensed:
- Using "VST" trademark/logo still requires following trademark guidelines
- But **trademark use is optional** - you don't have to display VST branding
- Plugin will still work in VST3 hosts without branding

### About Neural Network Weights:

Your trained model weights are your intellectual property:
- You can license them however you want
- Independent of dataset licenses (in most cases)
- Check dataset licenses for any publication/distribution restrictions

---

## Action Items

### Before Starting Commercial Development:

1. ✅ Verify you're using VST3 SDK 3.8.0+ (MIT licensed)
2. ⚠️ Decide on JUCE: GPL (free, open-source) vs Commercial (paid, closed-source) vs Skip it
3. ✅ Use RTNeural (MIT) for inference
4. ⚠️ For training data:
   - Generate with pyroomacoustics (MIT) - fully clear ✅
   - OR verify dataset license terms for commercial use
   - OR record your own IRs

### Before Publishing/Releasing:

1. Include license texts for all MIT dependencies (VST3 SDK, RTNeural, etc.)
2. If using JUCE GPL: Release your source code under GPL v3
3. If using JUCE Commercial: Verify license compliance
4. Check dataset licenses for any publication restrictions
5. Add copyright notices as required by dependency licenses

---

## Quick Reference: License Types

**MIT License** ✅
- Most permissive
- Commercial use: YES
- Closed source: YES
- Requires: License text + attribution

**BSD-3-Clause** ✅
- Very permissive (similar to MIT)
- Commercial use: YES
- Closed source: YES

**GPL v3** ⚠️
- Copyleft (viral)
- Commercial use: YES
- Closed source: NO (must provide source)
- Derivative works must also be GPL v3

**Creative Commons** ⚠️
- Varies widely (CC-BY, CC-BY-SA, CC-BY-NC, etc.)
- Check specific license variant
- Some prohibit commercial use (NC variants)

**Research/Academic Licenses** ⚠️
- Typically for research use only
- May require permission for commercial use
- Read terms carefully

---

## Conclusion

**The VST3 SDK moving to MIT license is HUGE** for the audio plugin development community! 🎉

**For pic2IR-VST**, you now have maximum flexibility:
- ✅ Can be fully open-source (MIT + GPL stack)
- ✅ Can be commercial closed-source (MIT stack + JUCE Commercial)
- ✅ Can be research/academic (any stack + any dataset)
- ✅ No Steinberg permission needed!
- ✅ No VST3 licensing fees!

This is the best time to build VST3 plugins! 🚀

---

## Resources

- **VST3 SDK**: https://github.com/steinbergmedia/vst3sdk
- **VST3 Licensing FAQ**: https://forums.steinberg.net/c/vst-3-sdk/
- **JUCE Licensing**: https://juce.com/juce-7-licence/
- **RTNeural**: https://github.com/jatinchowdhury18/RTNeural
- **Choose A License**: https://choosealicense.com/

---

**Last Updated**: October 25, 2025
**VST3 SDK Version**: 3.8.0 (MIT License)

This licensing information is provided for guidance only and is not legal advice. Please consult with a legal professional for specific licensing questions.
