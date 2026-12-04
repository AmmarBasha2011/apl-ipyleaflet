"""مولّد تلقائياً — مكتبة ipyleaflet لـ APL.

مكتبة ipyleaflet للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ipyleaflet، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IPYLEAFLET_FUNCS = {
    "يبيليفليت_فيلوسيتي_فيلوسيتي": "ipyleaflet.velocity.Velocity",
    "يبيليفليت_كساري_دس_دس_2_جسون": "ipyleaflet.xarray_ds.ds2json",
    "يبيليفليت_كساري_دس_دس_كس_إلى_جسون": "ipyleaflet.xarray_ds.ds_x_to_json",
    "يبيليفليت_ليفليت_PM_تيليس_لير": "ipyleaflet.leaflet.PMTilesLayer",
    "يبيليفليت_ليفليت_PM_تيليس_لير_أضف_ينسبيكتور": "ipyleaflet.leaflet.PMTilesLayer.add_inspector",
    "يبيليفليت_ليفليت_UI_لير": "ipyleaflet.leaflet.UILayer",
    "يبيليفليت_ليفليت_WKT_لير": "ipyleaflet.leaflet.WKTLayer",
    "يبيليفليت_ليفليت_WMS_لير": "ipyleaflet.leaflet.WMSLayer",
    "يبيليفليت_ليفليت_اتريبوتيون_كونترول": "ipyleaflet.leaflet.AttributionControl",
    "يبيليفليت_ليفليت_انت_مسار": "ipyleaflet.leaflet.AntPath",
    "يبيليفليت_ليفليت_انتظار_فور_تشانج": "ipyleaflet.leaflet.wait_for_change",
    "يبيليفليت_ليفليت_اويسوم_يكون": "ipyleaflet.leaflet.AwesomeIcon",
    "يبيليفليت_ليفليت_باسيماب_إلى_تيليس": "ipyleaflet.leaflet.basemap_to_tiles",
    "يبيليفليت_ليفليت_بان_استثناء": "ipyleaflet.leaflet.PaneException",
    "يبيليفليت_ليفليت_بوبوب": "ipyleaflet.leaflet.Popup",
    "يبيليفليت_ليفليت_بوبوب_أغلق_بوبوب": "ipyleaflet.leaflet.Popup.close_popup",
    "يبيليفليت_ليفليت_بوبوب_افتح_بوبوب": "ipyleaflet.leaflet.Popup.open_popup",
    "يبيليفليت_ليفليت_بوليجون": "ipyleaflet.leaflet.Polygon",
    "يبيليفليت_ليفليت_بوليلين": "ipyleaflet.leaflet.Polyline",
    "يبيليفليت_ليفليت_تشوروبليث": "ipyleaflet.leaflet.Choropleth",
    "يبيليفليت_ليفليت_تيل_لير": "ipyleaflet.leaflet.TileLayer",
    "يبيليفليت_ليفليت_تيل_لير_ريدراو": "ipyleaflet.leaflet.TileLayer.redraw",
    "يبيليفليت_ليفليت_تيل_لير_عند_حمّل": "ipyleaflet.leaflet.TileLayer.on_load",
    "يبيليفليت_ليفليت_جيو_JSON": "ipyleaflet.leaflet.GeoJSON",
    "يبيليفليت_ليفليت_جيو_JSON_عند_كليك": "ipyleaflet.leaflet.GeoJSON.on_click",
    "يبيليفليت_ليفليت_جيو_JSON_عند_هوفير": "ipyleaflet.leaflet.GeoJSON.on_hover",
    "يبيليفليت_ليفليت_جيو_بيانات": "ipyleaflet.leaflet.GeoData",
    "يبيليفليت_ليفليت_جيومان_دراو_كونترول": "ipyleaflet.leaflet.GeomanDrawControl",
    "يبيليفليت_ليفليت_جيومان_دراو_كونترول_امسح_نص": "ipyleaflet.leaflet.GeomanDrawControl.clear_text",
    "يبيليفليت_ليفليت_جيومان_دراو_كونترول_عند_دراو": "ipyleaflet.leaflet.GeomanDrawControl.on_draw",
    "يبيليفليت_ليفليت_جيومان_دراو_كونترول_عند_كليك": "ipyleaflet.leaflet.GeomanDrawControl.on_click",
    "يبيليفليت_ليفليت_دراو_كونترول": "ipyleaflet.leaflet.DrawControl",
    "يبيليفليت_ليفليت_دراو_كونترول_أساس": "ipyleaflet.leaflet.DrawControlBase",
    "يبيليفليت_ليفليت_دراو_كونترول_أساس_امسح": "ipyleaflet.leaflet.DrawControlBase.clear",
    "يبيليفليت_ليفليت_دراو_كونترول_أساس_امسح_بوليجونس": "ipyleaflet.leaflet.DrawControlBase.clear_polygons",
    "يبيليفليت_ليفليت_دراو_كونترول_أساس_امسح_بوليلينيس": "ipyleaflet.leaflet.DrawControlBase.clear_polylines",
    "يبيليفليت_ليفليت_دراو_كونترول_أساس_امسح_ريكتانجليس": "ipyleaflet.leaflet.DrawControlBase.clear_rectangles",
    "يبيليفليت_ليفليت_دراو_كونترول_أساس_امسح_سيركل_ماركيرس": "ipyleaflet.leaflet.DrawControlBase.clear_circle_markers",
    "يبيليفليت_ليفليت_دراو_كونترول_أساس_امسح_سيركليس": "ipyleaflet.leaflet.DrawControlBase.clear_circles",
    "يبيليفليت_ليفليت_دراو_كونترول_أساس_امسح_ماركيرس": "ipyleaflet.leaflet.DrawControlBase.clear_markers",
    "يبيليفليت_ليفليت_دراو_كونترول_أساس_عند_دراو": "ipyleaflet.leaflet.DrawControlBase.on_draw",
    "يبيليفليت_ليفليت_دراو_كونترول_كومباتيبيليتي": "ipyleaflet.leaflet.DrawControlCompatibility",
    "يبيليفليت_ليفليت_ديف_يكون": "ipyleaflet.leaflet.DivIcon",
    "يبيليفليت_ليفليت_راستير_لير": "ipyleaflet.leaflet.RasterLayer",
    "يبيليفليت_ليفليت_ريكتانجل": "ipyleaflet.leaflet.Rectangle",
    "يبيليفليت_ليفليت_زوم_كونترول": "ipyleaflet.leaflet.ZoomControl",
    "يبيليفليت_ليفليت_سكال_كونترول": "ipyleaflet.leaflet.ScaleControl",
    "يبيليفليت_ليفليت_سيرتش_كونترول": "ipyleaflet.leaflet.SearchControl",
    "يبيليفليت_ليفليت_سيرتش_كونترول_عند_فيتور_فاوند": "ipyleaflet.leaflet.SearchControl.on_feature_found",
    "يبيليفليت_ليفليت_سيرتش_كونترول_عند_لوكاتيون_فاوند": "ipyleaflet.leaflet.SearchControl.on_location_found",
    "يبيليفليت_ليفليت_سيركل": "ipyleaflet.leaflet.Circle",
    "يبيليفليت_ليفليت_سيركل_ماركير": "ipyleaflet.leaflet.CircleMarker",
    "يبيليفليت_ليفليت_طبّق": "ipyleaflet.leaflet.Map",
    "يبيليفليت_ليفليت_طبّق_أضف": "ipyleaflet.leaflet.Map.add",
    "يبيليفليت_ليفليت_طبّق_أضف_كونترول": "ipyleaflet.leaflet.Map.add_control",
    "يبيليفليت_ليفليت_طبّق_أضف_لير": "ipyleaflet.leaflet.Map.add_layer",
    "يبيليفليت_ليفليت_طبّق_احذف": "ipyleaflet.leaflet.Map.remove",
    "يبيليفليت_ليفليت_طبّق_احذف_كونترول": "ipyleaflet.leaflet.Map.remove_control",
    "يبيليفليت_ليفليت_طبّق_احذف_لير": "ipyleaflet.leaflet.Map.remove_layer",
    "يبيليفليت_ليفليت_طبّق_امسح": "ipyleaflet.leaflet.Map.clear",
    "يبيليفليت_ليفليت_طبّق_امسح_كونترولس": "ipyleaflet.leaflet.Map.clear_controls",
    "يبيليفليت_ليفليت_طبّق_امسح_ليرس": "ipyleaflet.leaflet.Map.clear_layers",
    "يبيليفليت_ليفليت_طبّق_ساف": "ipyleaflet.leaflet.Map.save",
    "يبيليفليت_ليفليت_طبّق_ستيل": "ipyleaflet.leaflet.MapStyle",
    "يبيليفليت_ليفليت_طبّق_سوبستيتوت": "ipyleaflet.leaflet.Map.substitute",
    "يبيليفليت_ليفليت_طبّق_سوبستيتوت_لير": "ipyleaflet.leaflet.Map.substitute_layer",
    "يبيليفليت_ليفليت_طبّق_عند_ينتيراكتيون": "ipyleaflet.leaflet.Map.on_interaction",
    "يبيليفليت_ليفليت_طبّق_فيت_باوندس": "ipyleaflet.leaflet.Map.fit_bounds",
    "يبيليفليت_ليفليت_طبّق_وبسيرف_اتريبوتيون_كونترول": "ipyleaflet.leaflet.Map.observe_attribution_control",
    "يبيليفليت_ليفليت_طبّق_وبسيرف_زوم_كونترول": "ipyleaflet.leaflet.Map.observe_zoom_control",
    "يبيليفليت_ليفليت_فول_سكرين_كونترول": "ipyleaflet.leaflet.FullScreenControl",
    "يبيليفليت_ليفليت_فيتور_جمّع": "ipyleaflet.leaflet.FeatureGroup",
    "يبيليفليت_ليفليت_فيديو_وفيرلي": "ipyleaflet.leaflet.VideoOverlay",
    "يبيليفليت_ليفليت_فيكتور_تيل_لير": "ipyleaflet.leaflet.VectorTileLayer",
    "يبيليفليت_ليفليت_فيكتور_تيل_لير_ريدراو": "ipyleaflet.leaflet.VectorTileLayer.redraw",
    "يبيليفليت_ليفليت_فيكتور_تيل_لير_ريسيت_فيتور_ستيل": "ipyleaflet.leaflet.VectorTileLayer.reset_feature_style",
    "يبيليفليت_ليفليت_فيكتور_تيل_لير_ضبط_فيتور_ستيل": "ipyleaflet.leaflet.VectorTileLayer.set_feature_style",
    "يبيليفليت_ليفليت_فيكتور_لير": "ipyleaflet.leaflet.VectorLayer",
    "يبيليفليت_ليفليت_قسّم_طبّق_كونترول": "ipyleaflet.leaflet.SplitMapControl",
    "يبيليفليت_ليفليت_كولورماب_كونترول": "ipyleaflet.leaflet.ColormapControl",
    "يبيليفليت_ليفليت_كونترول": "ipyleaflet.leaflet.Control",
    "يبيليفليت_ليفليت_كونترول_استثناء": "ipyleaflet.leaflet.ControlException",
    "يبيليفليت_ليفليت_لوكال_تيل_لير": "ipyleaflet.leaflet.LocalTileLayer",
    "يبيليفليت_ليفليت_ليجيند_كونترول": "ipyleaflet.leaflet.LegendControl",
    "يبيليفليت_ليفليت_ليجيند_كونترول_أضف_ليجيند_يليمينت": "ipyleaflet.leaflet.LegendControl.add_legend_element",
    "يبيليفليت_ليفليت_ليجيند_كونترول_احذف_ليجيند_يليمينت": "ipyleaflet.leaflet.LegendControl.remove_legend_element",
    "يبيليفليت_ليفليت_لير": "ipyleaflet.leaflet.Layer",
    "يبيليفليت_ليفليت_لير_استثناء": "ipyleaflet.leaflet.LayerException",
    "يبيليفليت_ليفليت_لير_جمّع": "ipyleaflet.leaflet.LayerGroup",
    "يبيليفليت_ليفليت_لير_جمّع_أضف": "ipyleaflet.leaflet.LayerGroup.add",
    "يبيليفليت_ليفليت_لير_جمّع_أضف_لير": "ipyleaflet.leaflet.LayerGroup.add_layer",
    "يبيليفليت_ليفليت_لير_جمّع_احذف": "ipyleaflet.leaflet.LayerGroup.remove",
    "يبيليفليت_ليفليت_لير_جمّع_احذف_لير": "ipyleaflet.leaflet.LayerGroup.remove_layer",
    "يبيليفليت_ليفليت_لير_جمّع_امسح": "ipyleaflet.leaflet.LayerGroup.clear",
    "يبيليفليت_ليفليت_لير_جمّع_امسح_ليرس": "ipyleaflet.leaflet.LayerGroup.clear_layers",
    "يبيليفليت_ليفليت_لير_جمّع_سوبستيتوت": "ipyleaflet.leaflet.LayerGroup.substitute",
    "يبيليفليت_ليفليت_لير_جمّع_سوبستيتوت_لير": "ipyleaflet.leaflet.LayerGroup.substitute_layer",
    "يبيليفليت_ليفليت_لير_عند_دبلكليك": "ipyleaflet.leaflet.Layer.on_dblclick",
    "يبيليفليت_ليفليت_لير_عند_كليك": "ipyleaflet.leaflet.Layer.on_click",
    "يبيليفليت_ليفليت_لير_عند_ماوسياوت": "ipyleaflet.leaflet.Layer.on_mouseout",
    "يبيليفليت_ليفليت_لير_عند_ماوسيدون": "ipyleaflet.leaflet.Layer.on_mousedown",
    "يبيليفليت_ليفليت_لير_عند_ماوسيوب": "ipyleaflet.leaflet.Layer.on_mouseup",
    "يبيليفليت_ليفليت_لير_عند_ماوسيوفير": "ipyleaflet.leaflet.Layer.on_mouseover",
    "يبيليفليت_ليفليت_ليرس_كونترول": "ipyleaflet.leaflet.LayersControl",
    "يبيليفليت_ليفليت_ماجنيفينج_جلاس": "ipyleaflet.leaflet.MagnifyingGlass",
    "يبيليفليت_ليفليت_ماركير": "ipyleaflet.leaflet.Marker",
    "يبيليفليت_ليفليت_ماركير_عند_موف": "ipyleaflet.leaflet.Marker.on_move",
    "يبيليفليت_ليفليت_ماركير_كلوستير": "ipyleaflet.leaflet.MarkerCluster",
    "يبيليفليت_ليفليت_مسار": "ipyleaflet.leaflet.Path",
    "يبيليفليت_ليفليت_ميسور_كونترول": "ipyleaflet.leaflet.MeasureControl",
    "يبيليفليت_ليفليت_ميسور_كونترول_أضف_اري_ونيت": "ipyleaflet.leaflet.MeasureControl.add_area_unit",
    "يبيليفليت_ليفليت_ميسور_كونترول_أضف_طول_ونيت": "ipyleaflet.leaflet.MeasureControl.add_length_unit",
    "يبيليفليت_ليفليت_هيتماب": "ipyleaflet.leaflet.Heatmap",
    "يبيليفليت_ليفليت_ويدجيت_كونترول": "ipyleaflet.leaflet.WidgetControl",
    "يبيليفليت_ليفليت_يكون": "ipyleaflet.leaflet.Icon",
    "يبيليفليت_ليفليت_يماج_سيرفيك": "ipyleaflet.leaflet.ImageService",
    "يبيليفليت_ليفليت_يماج_وفيرلي": "ipyleaflet.leaflet.ImageOverlay",
    "يبيليفليت_ليفليت_ينتيراكت_ميكسين": "ipyleaflet.leaflet.InteractMixin",
    "يبيليفليت_ليفليت_ينتيراكت_ميكسين_ينتيراكت": "ipyleaflet.leaflet.InteractMixin.interact",
}

IPYLEAFLET_CONSTS = {
    "يبيليفليت_ليفليت_يكستينسيون_فيرسيون": "ipyleaflet.leaflet.EXTENSION_VERSION",
    "يبيليفليت_يكستينسيون_فيرسيون": "ipyleaflet.EXTENSION_VERSION",
}

IMPORT_MODULES = ['ipyleaflet', 'ipyleaflet.leaflet', 'ipyleaflet.velocity', 'ipyleaflet.xarray_ds']
IMPORT_CHECK = r"(?<![\w.])(?:ipyleaflet)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IPYLEAFLET_HELP = [
    "# ipyleaflet - مكتبة ipyleaflet للغة APL",
]

_IPYLEAFLET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ipyleaflet_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IPYLEAFLET_CONSTS:
        return IPYLEAFLET_CONSTS[word]
    if word in IPYLEAFLET_FUNCS:
        return IPYLEAFLET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IPYLEAFLET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IPYLEAFLET_TOKEN.sub(_ipyleaflet_replace, text)
