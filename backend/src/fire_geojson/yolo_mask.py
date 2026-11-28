import numpy as np


def predict_mask(model, image, fire_class=None, device=None):
    result = model.predict(image, device=device, retina_masks=True, verbose=False)[0]
    semantic = getattr(result, "semantic_mask", None)
    if fire_class is None:
        fire_class = 1 if semantic is not None else 0

    if semantic is not None:
        return (semantic.data == fire_class).byte().cpu().numpy() * 255

    mask = np.zeros(result.orig_shape, dtype=np.uint8)
    if result.masks is not None:
        for i, class_id in enumerate(result.boxes.cls.tolist()):
            if class_id == fire_class:
                pixels = result.masks[i].data[0].bool().cpu().numpy()
                mask[pixels] = 255
    return mask