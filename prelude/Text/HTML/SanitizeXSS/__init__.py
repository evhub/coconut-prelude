#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc7aee7c0

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Text/HTML/SanitizeXSS/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.HTML.SanitizeXSS (the xss-sanitize package): HTML from people who aren't
to be trusted, without what could run scripts. What's left are the elements,
the attributes, and the CSS that are known to be harmless.

    sanitize("<a href='javascript:evil()' title='x'>hi</a><script>evil()</script>") == (
        '<a title="x">hi</a>'
    )
    sanitizeBalance("<b>unclosed") == "<b>unclosed</b>"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Network.URI import escapeURIString  #15 (line in Coconut source)
from prelude.Network.URI import isAllowedInURI  #15 (line in Coconut source)
from prelude.Network.URI import parseURIReference  #15 (line in Coconut source)
from prelude.Text.HTML.SanitizeXSS.Css import sanitizeCSS  #16 (line in Coconut source)
from prelude.Text.HTML.TagSoup import canonicalizeTags  #17 (line in Coconut source)
from prelude.Text.HTML.TagSoup import parseOptionsEntities  #17 (line in Coconut source)
from prelude.Text.HTML.TagSoup import parseTagsOptions  #17 (line in Coconut source)
from prelude.Text.HTML.TagSoup import renderOptions  #17 (line in Coconut source)
from prelude.Text.HTML.TagSoup import renderTagsOptions  #17 (line in Coconut source)
from prelude.Text.HTML.TagSoup import Tag  #17 (line in Coconut source)
from prelude.Text.HTML.TagSoup import TagClose  #17 (line in Coconut source)
from prelude.Text.HTML.TagSoup import TagOpen  #17 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    Tags = _coconut.TypeAliasType("Tags", '_coconut.typing.Sequence[Tag[str]]')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    Tags = _coconut_type_alias('Tags', '_coconut.typing.Sequence[Tag[str]]', _coconut.globals())  #28 (line in Coconut source)



# What's harmless:


#: elements that have nothing in them
_VOID: T.FrozenSet[str] = _coconut.frozenset([*"""
    area base br col command embed hr img input keygen link meta param source track
    wbr
""".split()])  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)

#: of HTML, MathML, and SVG
_TAGS: T.FrozenSet[str] = _coconut.frozenset([*"""
    a abbr acronym address area article aside audio b big blockquote br button
    canvas caption center circle cite clipPath code col colgroup command datagrid
    datalist dd defs del desc details dfn dialog dir div dl dt ellipse em
    event-source fieldset figcaption figure font font-face font-face-name
    font-face-src footer form g glyph h1 h2 h3 h4 h5 h6 header hkern hr i img input
    ins kbd keygen label legend li line m maction main map marker math menu merror
    metadata meter mfrac mi missing-glyph mmultiscripts mn mo mover mpadded mpath
    mphantom mprescripts mroot mrow mspace msqrt mstyle msub msubsup msup mtable mtd
    mtext mtr multicol munder munderover nav nextid none ol optgroup option output p
    path polygon polyline pre progress q rect s samp section select small sound
    source spacer span stop strike strong sub sup svg switch table tbody td text
    textarea tfoot th thead time title tr tspan tt u ul var video
""".split()])  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)

#: without those of SVG that can refer to other things
_ATTRIBUTES: T.FrozenSet[str] = _coconut.frozenset([*"""
    abbr accent-height accept accept-charset accesskey accumulate action actiontype
    additive align alphabetic alt arabic-form ascent attributeName attributeType
    autocomplete autofocus axis background balance baseProfile bbox begin bgcolor
    bgproperties border bordercolor bordercolordark bordercolorlight bottompadding
    by calcMode cap-height cellpadding cellspacing ch challenge char charoff charset
    checked choff cite class clear color color-rendering cols colspan columnalign
    columnlines columnspacing columnspan compact content contenteditable controls
    coords cx cy d datafld datapagesize datasrc datetime default delay depth descent
    dir disabled display displaystyle draggable dur dx dy dynsrc enctype end
    equalcolumns equalrows face fence fill-opacity fill-rule font-family font-size
    font-stretch font-style font-variant font-weight fontstyle fontweight for form
    frame from fx fy g1 g2 galleryimg glyph-name gradientUnits gutter hanging
    headers height hidden hidefocus high horiz-adv-x horiz-origin-x href hreflang
    hspace icon id ideographic inputmode ismap k keyPoints keySplines keyTimes
    keytype label lang leftspacing linethickness list longdesc loop loopcount
    loopend loopstart low lowsrc lspace markerHeight markerUnits markerWidth
    mathbackground mathcolor mathematical mathvariant max maxlength maxsize media
    method min minsize multiple name nohref noshade nowrap offset opacity open
    optimum orient origin other overline-position overline-thickness panose-1 path
    pathLength pattern ping point-size points pqg preserveAspectRatio prompt r
    radiogroup readonly refX refY rel repeat-max repeat-min repeatCount repeatDur
    replace required requiredExtensions requiredFeatures restart rev rightspacing
    rotate rowalign rowlines rows rowspacing rowspan rspace rules rx ry scope
    scriptlevel selected selection separator shape size slope span src start stemh
    stemv step stop-color stop-opacity stretchy strikethrough-position
    strikethrough-thickness stroke-dasharray stroke-dashoffset stroke-linecap
    stroke-linejoin stroke-miterlimit stroke-opacity stroke-width style summary
    suppress systemLanguage tabindex target template text-anchor title to toppadding
    transform type u1 u2 underline-position underline-thickness unicode
    unicode-range units-per-em unselectable urn usemap valign value values variable
    version viewBox visibility volume vrml vspace width widths wrap x x-height x1 x2
    xlink:actuate xlink:arcrole xlink:href xlink:role xlink:show xlink:title
    xlink:type xml:base xml:lang xml:space xmlns xmlns:xlink y y1 y2 zoomAndPan
""".split()])  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)

#: attributes that are URIs
_URI_ATTRIBUTES: T.FrozenSet[str] = _coconut.frozenset([*"""
    href src cite action longdesc xlink:href xml:base
""".split()])  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)

#: what those URIs can start with
_SCHEMES: T.FrozenSet[str] = _coconut.frozenset([*"""
    ed2k ftp http https irc mailto news gopher nntp telnet webcal xmpp callto feed
    urn aim rsync tag ssh sftp rtsp afs
""".split()])  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)

#: elements that go with everything inside them
_CLEARED = _coconut.frozenset(["script", "style"])  #105 (line in Coconut source)


def safeTagName(name: str) -> bool:  #108 (line in Coconut source)
    """
    safeTagName :: Text -> Bool
    """  #111 (line in Coconut source)
    return name in _TAGS  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeTagName)  #108 (line in Coconut source)


def _is_clearable(name: str) -> bool:  #115 (line in Coconut source)
    return name in _CLEARED  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_clearable)  #115 (line in Coconut source)


if TYPE_CHECKING:  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    def sanitizeAttribute(attr: (_coconut.typing.Tuple[str, str])) -> Maybe[(_coconut.typing.Tuple[str, str])]:  #118 (line in Coconut source)
        """
    sanitizeAttribute :: (Text, Text) -> Maybe (Text, Text)
    -- an attribute, if it's harmless, with the harmless parts of its CSS
    """  #118 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #118 (line in Coconut source)
            if _coconut.isinstance(attr, _coconut.tuple) and _coconut.len(attr) == 2:  #118 (line in Coconut source)
                pass  #118 (line in Coconut source)
            else:  #118 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(attr, attr if not _coconut.isinstance(attr, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #118 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((attr,)))  #124 (line in Coconut source)
        if _coconut.isinstance(attr, _coconut.abc.Sequence) and _coconut.len(attr) == 2 and _coconut.bool():  #124 (line in Coconut source)
            _coconut_case_item_0 = attr[0]  # pyright: ignore[reportGeneralTypeIssues]  #124 (line in Coconut source)
            assert _coconut_case_item_0 == "style"  #124 (line in Coconut source)
            _coconut_case_value_0 = attr[1]  # pyright: ignore[reportGeneralTypeIssues]  #124 (line in Coconut source)
            _coconut_where_css_0 = sanitizeCSS(_coconut_case_value_0)  #125 (line in Coconut source)
            return Just(("style", _coconut_where_css_0)) if _coconut_where_css_0 else nothing  #124 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((attr,)))  #126 (line in Coconut source)
        if _coconut.isinstance(attr, _coconut.abc.Sequence) and _coconut.len(attr) == 2:  #126 (line in Coconut source)
            name = attr[0]  # pyright: ignore[reportGeneralTypeIssues]  #126 (line in Coconut source)
            _coconut_case_value_1 = attr[1]  # pyright: ignore[reportGeneralTypeIssues]  #126 (line in Coconut source)
            _coconut_case_attr_0 = attr  #127 (line in Coconut source)
            return (Just(_coconut_case_attr_0)  #127 (line in Coconut source)
                if name in _ATTRIBUTES and (name not in _URI_ATTRIBUTES or sanitaryURI(_coconut_case_value_1))  #128 (line in Coconut source)
                else nothing)  #129 (line in Coconut source)


        raise _coconut.NotImplementedError  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    @_coconut_match_params('0 attr', {"attr": '(_coconut.typing.Tuple[str, str])', "return": 'Maybe[(_coconut.typing.Tuple[str, str])]'})  #118 (line in Coconut source)
    def sanitizeAttribute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)
        """
    sanitizeAttribute :: (Text, Text) -> Maybe (Text, Text)
    -- an attribute, if it's harmless, with the harmless parts of its CSS
    """  #118 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
        if not _coconut_match_check_0:  #124 (line in Coconut source)
            if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #124 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2) and (_coconut_match_temp_0[0] == "style"):  #124 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_0[1]  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                value = _coconut_match_set_name_value  #124 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #124 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(("style", value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #124 (line in Coconut source)

                _coconut_where_css_0 = sanitizeCSS(value)  #125 (line in Coconut source)
                if _coconut_where_css_0:  #124 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(("style", _coconut_where_css_0))  #124 (line in Coconut source)
                return nothing  #124 (line in Coconut source)


        if not _coconut_match_check_0:  #126 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("attr" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("attr")  #126 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #126 (line in Coconut source)
                    _coconut_match_set_name_attr = _coconut_match_temp_1  #126 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_1[0]  #126 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_1[1]  #126 (line in Coconut source)
                    if not _coconut_match_kwargs:  #126 (line in Coconut source)
                        _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #126 (line in Coconut source)
                name = _coconut_match_set_name_name  #126 (line in Coconut source)
                value = _coconut_match_set_name_value  #126 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #126 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((name, value) as attr)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #126 (line in Coconut source)

                if name in _ATTRIBUTES and (name not in _URI_ATTRIBUTES or sanitaryURI(value)):  #128 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(attr)  #127 (line in Coconut source)
                return nothing  #129 (line in Coconut source)



        if _coconut_match_check_0 is False:  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sanitizeAttribute', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)




def sanitaryURI(uri: str) -> bool:  #133 (line in Coconut source)
    """
    sanitaryURI :: Text -> Bool
    -- whether a URI is relative, or has one of the schemes that are harmless
    """  #137 (line in Coconut source)
    _coconut_case_match_to_0 = parseURIReference(_escaped(uri))  #138 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #139 (line in Coconut source)
    if TYPE_CHECKING:  #139 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #139 (line in Coconut source)
        _coconut_match_set_name_parsed = _coconut.unmatched  #139 (line in Coconut source)
        parsed = _coconut.unmatched  #139 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #139 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #139 (line in Coconut source)
            _coconut_match_set_name_parsed = _coconut_match_temp_2[0]  #139 (line in Coconut source)
            _coconut_case_match_check_0 = True  #139 (line in Coconut source)
    if _coconut_case_match_check_0:  #139 (line in Coconut source)
        parsed = _coconut_match_set_name_parsed  #139 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #139 (line in Coconut source)
        return (not parsed.uriScheme or parsed.uriScheme[:-1].lower() in _SCHEMES)  #140 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #142 (line in Coconut source)
        if TYPE_CHECKING:  #142 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #142 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #142 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #142 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #142 (line in Coconut source)
                _coconut_case_match_check_0 = True  #142 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #142 (line in Coconut source)
            return False  #142 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #138 (line in Coconut source)
        if TYPE_CHECKING:  #138 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #138 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #138 (line in Coconut source)
                _coconut.match_already_handled()  #138 (line in Coconut source)
            else:  #138 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #138 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #138 (line in Coconut source)

    raise _coconut_MatchError('match parseURIReference(_escaped(uri)):', _coconut_case_match_to_0)  #138 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sanitaryURI)  #133 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def _escaped(uri: str) -> str:  #145 (line in Coconut source)
    """A URI with its other characters, as UTF-8, escaped; %s are left alone."""  #146 (line in Coconut source)
    return _coconut_tail_call_of(escapeURIString)(isAllowedInURI, uri.encode("utf-8", "replace").decode("latin-1"))  #147 (line in Coconut source)


# Filters of tags:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escaped)  #145 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def safeTags(tags: Tags) -> Tags:  #153 (line in Coconut source)
    """
    safeTags :: [Tag Text] -> [Tag Text]
    -- without the tags and attributes that might do harm
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(safeTagsCustom)(safeTagName, sanitizeAttribute, tags)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeTags)  #153 (line in Coconut source)


def safeTagsCustom(  #161 (line in Coconut source)
    is_safe: _coconut.typing.Callable[[str], bool],  #162 (line in Coconut source)
    sanitize_attr: _coconut.typing.Callable[[(_coconut.typing.Tuple[str, str])], Maybe[(_coconut.typing.Tuple[str, str])]],  #163 (line in Coconut source)
    tags: Tags  #164 (line in Coconut source)
    ) -> Tags:  #165 (line in Coconut source)
    """
    safeTagsCustom :: (Text -> Bool) -> ((Text, Text) -> Maybe (Text, Text)) -> [Tag Text] -> [Tag Text]
    -- safeTags with other ideas of what's harmless, such as one that allows a
    --  few more tags than safeTagName
    """  #170 (line in Coconut source)
    return [  #171 (line in Coconut source)
        found  #172 (line in Coconut source)
        for tag in tags  #173 (line in Coconut source)
        for found in _sanitized(is_safe, sanitize_attr, tag)]  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeTagsCustom)  #161 (line in Coconut source)


if TYPE_CHECKING:  #178 (line in Coconut source)
    def _sanitized(is_safe: _coconut.typing.Callable[[str], bool], sanitize_attr: _coconut.typing.Callable[[(_coconut.typing.Tuple[str, str])], Maybe[(_coconut.typing.Tuple[str, str])]], tag: Tag[str]) -> Tags:  #178 (line in Coconut source)
        """A tag as it's allowed to be, or nothing."""  #178 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #185 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #186 (line in Coconut source)
        if _coconut.isinstance(tag, TagClose):  #185 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(TagClose)(tag))[0]  #185 (line in Coconut source)
            _coconut_case_tag_0 = tag  #185 (line in Coconut source)
            return [_coconut_case_tag_0,] if is_safe(_coconut_case_name_0) else []  #185 (line in Coconut source)
        if _coconut.isinstance(tag, TagOpen):  #188 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(TagOpen)(tag))[0]  #188 (line in Coconut source)
            attrs = _coconut.data_fields_tuple(_coconut.fields_of(TagOpen)(tag))[1]  #188 (line in Coconut source)
            return [TagOpen(_coconut_case_name_1, [attr.x for attr in map(sanitize_attr, attrs) if (isinstance)(attr, Just)]),  #188 (line in Coconut source)
                ] if is_safe(_coconut_case_name_1) else []  #190 (line in Coconut source)
        return [tag,]  #191 (line in Coconut source)


else:  #178 (line in Coconut source)
    @_coconut_match_params('0 is_safe, sanitize_attr, tag', {"is_safe": '_coconut.typing.Callable[[str], bool]', "sanitize_attr": '_coconut.typing.Callable[[(_coconut.typing.Tuple[str, str])], Maybe[(_coconut.typing.Tuple[str, str])]]', "tag": 'Tag[str]', "return": 'Tags'})  #178 (line in Coconut source)
    def _sanitized(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)
        """A tag as it's allowed to be, or nothing."""  #178 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #178 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #178 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #178 (line in Coconut source)
        if not _coconut_match_check_1:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("is_safe" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tag" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_set_name_is_safe = _coconut_match_args[0]  #185 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tag")  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, TagClose if TYPE_CHECKING or _coconut_type(TagClose) is _coconut_type else _coconut_checkable(TagClose)):  #185 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_match_temp_4  #185 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #185 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #185 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #185 (line in Coconut source)
                        if not _coconut_match_kwargs:  #185 (line in Coconut source)
                            _coconut_match_check_1 = True  #185 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #185 (line in Coconut source)
                        _coconut_match_check_1 = None  #185 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, TagClose, 'TagClose', 1, ())  #185 (line in Coconut source)
            if _coconut_match_check_1:  #185 (line in Coconut source)
                is_safe = _coconut_match_set_name_is_safe  #185 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #185 (line in Coconut source)
                name = _coconut_match_set_name_name  #185 (line in Coconut source)

                return [tag,] if is_safe(name) else []  #185 (line in Coconut source)

        if not _coconut_match_check_1:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("is_safe" not in _coconut_match_kwargs) and ("sanitize_attr" not in _coconut_match_kwargs):  #186 (line in Coconut source)
                _coconut_match_set_name_is_safe = _coconut_match_args[0]  #186 (line in Coconut source)
                _coconut_match_set_name_sanitize_attr = _coconut_match_args[1]  #186 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #186 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, TagOpen if TYPE_CHECKING or _coconut_type(TagOpen) is _coconut_type else _coconut_checkable(TagOpen)):  #186 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #186 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #186 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_7[0]  #186 (line in Coconut source)
                        _coconut_match_set_name_attrs = _coconut_match_temp_7[1]  #186 (line in Coconut source)
                        if not _coconut_match_kwargs:  #186 (line in Coconut source)
                            _coconut_match_check_1 = True  #186 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #186 (line in Coconut source)
                        _coconut_match_check_1 = None  #186 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, TagOpen, 'TagOpen', 2, ())  #186 (line in Coconut source)
            if _coconut_match_check_1:  #186 (line in Coconut source)
                is_safe = _coconut_match_set_name_is_safe  #186 (line in Coconut source)
                sanitize_attr = _coconut_match_set_name_sanitize_attr  #186 (line in Coconut source)
                name = _coconut_match_set_name_name  #186 (line in Coconut source)
                attrs = _coconut_match_set_name_attrs  #186 (line in Coconut source)

                return [TagOpen(name, [  #187 (line in Coconut source)
                        attr.x for attr in map(sanitize_attr, attrs) if (isinstance)(attr, Just)]),  #188 (line in Coconut source)
                    ] if is_safe(name) else []  #190 (line in Coconut source)

        if not _coconut_match_check_1:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tag" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tag")  #191 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_8  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_1 = True  #191 (line in Coconut source)
            if _coconut_match_check_1:  #191 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #191 (line in Coconut source)

                return [tag,]  #191 (line in Coconut source)



        if not _coconut_match_check_1:  #178 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sanitized', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #178 (line in Coconut source)




@_coconut_tco  #194 (line in Coconut source)
def clearTags(tags: Tags) -> Tags:  #194 (line in Coconut source)
    """
    clearTags :: [Tag Text] -> [Tag Text]
    -- without what's in scripts and styles, whether they're closed or not
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(clearTagsCustom)(_is_clearable, tags)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearTags)  #194 (line in Coconut source)


def clearTagsCustom(is_clearable: _coconut.typing.Callable[[str], bool], tags: Tags) -> Tags:  #202 (line in Coconut source)
    """
    clearTagsCustom :: (Text -> Bool) -> [Tag Text] -> [Tag Text]
    """  #205 (line in Coconut source)
    return [  #206 (line in Coconut source)
        tag  #207 (line in Coconut source)
        for _, _, tag in scan(  #208 (line in Coconut source)
            _coconut_partial(_clear, is_clearable),  #209 (line in Coconut source)
            tags,  #210 (line in Coconut source)
            (None, 0, None))  #211 (line in Coconut source)
        if tag is not None]  #213 (line in Coconut source)


#: the element that's being cleared, how many more of it are open in it, and a
#:  tag, if it's to stay
if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearTagsCustom)  #202 (line in Coconut source)


if TYPE_CHECKING:  #219 (line in Coconut source)
    _Clearing = _coconut.TypeAliasType("_Clearing", '(_coconut.typing.Tuple[_coconut.typing.Optional[str], int, _coconut.typing.Optional[Tag[str]]])')  # type: _coconut.typing.TypeAlias  #219 (line in Coconut source)
else:  #219 (line in Coconut source)
    _Clearing = _coconut_type_alias('_Clearing', '(_coconut.typing.Tuple[_coconut.typing.Optional[str], int, _coconut.typing.Optional[Tag[str]]])', _coconut.globals())  #219 (line in Coconut source)



if TYPE_CHECKING:  #222 (line in Coconut source)
    def _clear(is_clearable: _coconut.typing.Callable[[str], bool], state: _Clearing, tag: Tag[str]) -> _Clearing:  #222 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #228 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #231 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #228 (line in Coconut source)
        _coconut_case_item_1 = state  #228 (line in Coconut source)
        if _coconut.isinstance(tag, TagOpen) and _coconut.bool():  #228 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #228 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 3  #228 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #228 (line in Coconut source)
            assert _coconut_case_item_2 is None  #228 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(TagOpen)(tag))[0]  #228 (line in Coconut source)
            _coconut_case_tag_1 = tag  #228 (line in Coconut source)
            return (_coconut_case_name_2 if is_clearable(_coconut_case_name_2) else None, 0, _coconut_case_tag_1)  #229 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #230 (line in Coconut source)
        if _coconut.isinstance(state, _coconut.abc.Sequence) and not _coconut.isinstance(state, (_coconut.str, _coconut.bytes)) and _coconut.len(state) == 3 and _coconut.bool():  #230 (line in Coconut source)
            _coconut_case_tag_2 = _coconut_sentinel  #230 (line in Coconut source)
            _coconut_case_item_3 = state[0]  # pyright: ignore[reportGeneralTypeIssues]  #230 (line in Coconut source)
            assert _coconut_case_item_3 is None  #230 (line in Coconut source)
            return (None, 0, _coconut_case_tag_2)  #230 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #231 (line in Coconut source)
        _coconut_case_item_4 = state  #231 (line in Coconut source)
        if _coconut.isinstance(tag, TagOpen) and _coconut.bool():  #231 (line in Coconut source)
            _coconut_case_name_3 = _coconut_sentinel  #231 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #231 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 3  #231 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(TagOpen)(tag))[0]  #231 (line in Coconut source)
            _coconut_case_depth_0 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #231 (line in Coconut source)
            return (_coconut_case_name_3, _coconut_case_depth_0 + 1, None)  #231 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #232 (line in Coconut source)
        _coconut_case_item_6 = state  #232 (line in Coconut source)
        if _coconut.isinstance(tag, TagClose) and _coconut.bool():  #232 (line in Coconut source)
            _coconut_case_name_4 = _coconut_case_tag_3 = _coconut_sentinel  #232 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #232 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 3  #232 (line in Coconut source)
            _coconut_case_item_7 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #232 (line in Coconut source)
            assert _coconut_case_item_7 == 0  #232 (line in Coconut source)
            _coconut_case_item_8 = _coconut.data_fields_tuple(_coconut.fields_of(TagClose)(tag))[0]  #232 (line in Coconut source)
            return (None, 0, _coconut_case_tag_3)  #232 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #233 (line in Coconut source)
        _coconut_case_item_9 = state  #233 (line in Coconut source)
        if _coconut.isinstance(tag, TagClose) and _coconut.bool():  #233 (line in Coconut source)
            _coconut_case_name_5 = _coconut_sentinel  #233 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_9, (_coconut.str, _coconut.bytes))  #233 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 3  #233 (line in Coconut source)
            _coconut_case_item_10 = _coconut.data_fields_tuple(_coconut.fields_of(TagClose)(tag))[0]  #233 (line in Coconut source)
            _coconut_case_depth_1 = _coconut_case_item_9[1]  # pyright: ignore[reportGeneralTypeIssues]  #233 (line in Coconut source)
            return (_coconut_case_name_5, _coconut_case_depth_1 - 1, None)  #233 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #234 (line in Coconut source)
        if _coconut.isinstance(state, _coconut.abc.Sequence) and not _coconut.isinstance(state, (_coconut.str, _coconut.bytes)) and _coconut.len(state) == 3:  #234 (line in Coconut source)
            _coconut_case_name_6 = _coconut_sentinel  #234 (line in Coconut source)
            _coconut_case_depth_2 = state[1]  # pyright: ignore[reportGeneralTypeIssues]  #234 (line in Coconut source)
            return (_coconut_case_name_6, _coconut_case_depth_2, None)  #234 (line in Coconut source)


        raise _coconut.NotImplementedError  #222 (line in Coconut source)
else:  #222 (line in Coconut source)
    @_coconut_match_params('2 is_clearable, state, tag', {"is_clearable": '_coconut.typing.Callable[[str], bool]', "state": '_Clearing', "tag": 'Tag[str]', "return": '_Clearing'})  #222 (line in Coconut source)
    def _clear(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #222 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #222 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #222 (line in Coconut source)
        if not _coconut_match_check_2:  #228 (line in Coconut source)
            if not TYPE_CHECKING:  #228 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if 2 <= _coconut_match_args_len <= 3 else -1  #228 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #228 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #228 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("is_clearable" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tag" in _coconut_match_kwargs)):  #228 (line in Coconut source)
                    _coconut_match_set_name_is_clearable = _coconut_match_args[0]  #228 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #228 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tag")  #228 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 3) and (_coconut_match_temp_9[0] is None) and (_coconut.isinstance(_coconut_match_temp_10, TagOpen if TYPE_CHECKING or _coconut_type(TagOpen) is _coconut_type else _coconut_checkable(TagOpen))):  #228 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_10  #228 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #228 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #228 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_11[0]  #228 (line in Coconut source)
                            if not _coconut_match_kwargs:  #228 (line in Coconut source)
                                _coconut_match_check_2 = True  #228 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #228 (line in Coconut source)
                            _coconut_match_check_2 = None  #228 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_10, TagOpen, 'TagOpen', 2, ())  #228 (line in Coconut source)
                if _coconut_match_check_2:  #228 (line in Coconut source)
                    is_clearable = _coconut_match_set_name_is_clearable  #228 (line in Coconut source)
                    tag = _coconut_match_set_name_tag  #228 (line in Coconut source)
                    name = _coconut_match_set_name_name  #228 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #228 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(is_clearable, (None, _, _), TagOpen(name, _) as tag)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #228 (line in Coconut source)

                    return (name if is_clearable(name) else None, 0, tag)  #229 (line in Coconut source)

        if not _coconut_match_check_2:  #230 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #230 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #230 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tag" in _coconut_match_kwargs)):  #230 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #230 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tag")  #230 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 3) and (_coconut_match_temp_12[0] is None):  #230 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_13  #230 (line in Coconut source)
                        if not _coconut_match_kwargs:  #230 (line in Coconut source)
                            _coconut_match_check_2 = True  #230 (line in Coconut source)
                if _coconut_match_check_2:  #230 (line in Coconut source)
                    tag = _coconut_match_set_name_tag  #230 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #230 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (None, _, _), tag)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #230 (line in Coconut source)

                    return (None, 0, tag)  #230 (line in Coconut source)

        if not _coconut_match_check_2:  #231 (line in Coconut source)
            if not TYPE_CHECKING:  #231 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 3 else -1  #231 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #231 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #231 (line in Coconut source)
                if _coconut_match_args_len == 3:  #231 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #231 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2]  #231 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 3) and (_coconut.isinstance(_coconut_match_temp_15, TagOpen if TYPE_CHECKING or _coconut_type(TagOpen) is _coconut_type else _coconut_checkable(TagOpen))):  #231 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_14[0]  #231 (line in Coconut source)
                        _coconut_match_set_name_depth = _coconut_match_temp_14[1]  #231 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #231 (line in Coconut source)
                        name = _coconut_match_set_name_name  #231 (line in Coconut source)
                        if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_16[0] == name):  #231 (line in Coconut source)
                            if not _coconut_match_kwargs:  #231 (line in Coconut source)
                                _coconut_match_check_2 = True  #231 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #231 (line in Coconut source)
                            _coconut_match_check_2 = None  #231 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_15, TagOpen, 'TagOpen', 2, ())  #231 (line in Coconut source)
                if _coconut_match_check_2:  #231 (line in Coconut source)
                    name = _coconut_match_set_name_name  #231 (line in Coconut source)
                    depth = _coconut_match_set_name_depth  #231 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #231 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (name, depth, _), TagOpen(==name, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #231 (line in Coconut source)

                    return (name, depth + 1, None)  #231 (line in Coconut source)

        if not _coconut_match_check_2:  #232 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #232 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #232 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tag" in _coconut_match_kwargs)):  #232 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1]  #232 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tag")  #232 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 3) and (_coconut_match_temp_17[1] == 0) and (_coconut.isinstance(_coconut_match_temp_18, TagClose if TYPE_CHECKING or _coconut_type(TagClose) is _coconut_type else _coconut_checkable(TagClose))):  #232 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_17[0]  #232 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_18  #232 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
                        name = _coconut_match_set_name_name  #232 (line in Coconut source)
                        if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_19[0] == name):  #232 (line in Coconut source)
                            if not _coconut_match_kwargs:  #232 (line in Coconut source)
                                _coconut_match_check_2 = True  #232 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #232 (line in Coconut source)
                            _coconut_match_check_2 = None  #232 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_18, TagClose, 'TagClose', 1, ())  #232 (line in Coconut source)
                if _coconut_match_check_2:  #232 (line in Coconut source)
                    name = _coconut_match_set_name_name  #232 (line in Coconut source)
                    tag = _coconut_match_set_name_tag  #232 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #232 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (name, 0, _), TagClose(==name) as tag)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #232 (line in Coconut source)

                    return (None, 0, tag)  #232 (line in Coconut source)

        if not _coconut_match_check_2:  #233 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #233 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #233 (line in Coconut source)
                if _coconut_match_args_len == 3:  #233 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1]  #233 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[2]  #233 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 3) and (_coconut.isinstance(_coconut_match_temp_21, TagClose if TYPE_CHECKING or _coconut_type(TagClose) is _coconut_type else _coconut_checkable(TagClose))):  #233 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_20[0]  #233 (line in Coconut source)
                        _coconut_match_set_name_depth = _coconut_match_temp_20[1]  #233 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                        name = _coconut_match_set_name_name  #233 (line in Coconut source)
                        if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_22[0] == name):  #233 (line in Coconut source)
                            if not _coconut_match_kwargs:  #233 (line in Coconut source)
                                _coconut_match_check_2 = True  #233 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #233 (line in Coconut source)
                            _coconut_match_check_2 = None  #233 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_21, TagClose, 'TagClose', 1, ())  #233 (line in Coconut source)
                if _coconut_match_check_2:  #233 (line in Coconut source)
                    name = _coconut_match_set_name_name  #233 (line in Coconut source)
                    depth = _coconut_match_set_name_depth  #233 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #233 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (name, depth, _), TagClose(==name))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #233 (line in Coconut source)

                    return (name, depth - 1, None)  #233 (line in Coconut source)

        if not _coconut_match_check_2:  #234 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #234 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #234 (line in Coconut source)
                if _coconut_match_args_len == 3:  #234 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1]  #234 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) == 3):  #234 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_23[0]  #234 (line in Coconut source)
                        _coconut_match_set_name_depth = _coconut_match_temp_23[1]  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_2 = True  #234 (line in Coconut source)
                if _coconut_match_check_2:  #234 (line in Coconut source)
                    name = _coconut_match_set_name_name  #234 (line in Coconut source)
                    depth = _coconut_match_set_name_depth  #234 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #234 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (name, depth, _), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #234 (line in Coconut source)

                    return (name, depth, None)  #234 (line in Coconut source)



        if not _coconut_match_check_2:  #222 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _clear', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #222 (line in Coconut source)




def balanceTags(tags: Tags) -> Tags:  #237 (line in Coconut source)
    """
    balanceTags :: [Tag Text] -> [Tag Text]
    -- with the tags that are missing: one that opens what's closed without
    --  having been opened, and ones that close what was left open
    """  #242 (line in Coconut source)
    # the elements that are open are a stack of pairs, and what comes of each
    #  tag is a list, for it can be several
    unclosed, balanced = reduce(_balance, tags, ((), []))  #245 (line in Coconut source)
    return [  #246 (line in Coconut source)
        *flatten(balanced),  #247 (line in Coconut source)
        *(TagClose(name) for name in _names_in(unclosed) if name not in _VOID)]  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(balanceTags)  #237 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def _names_in(stack: T.Any) -> _coconut.typing.Iterable[str]:  #252 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(lambda rest: rest or None, stack)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names_in)  #252 (line in Coconut source)


if TYPE_CHECKING:  #256 (line in Coconut source)
    @_coconut_tco  #256 (line in Coconut source)
    def _balance(state: (_coconut.typing.Tuple[T.Any, T.List[Tags]]), tag: Tag[str]) -> (_coconut.typing.Tuple[T.Any, T.List[Tags]]):  #256 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #258 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #260 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #262 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #264 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #258 (line in Coconut source)
        _coconut_case_item_11 = state  #258 (line in Coconut source)
        if _coconut.isinstance(tag, TagOpen) and _coconut.bool():  #258 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence)  #258 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) == 2  #258 (line in Coconut source)
            _coconut_case_unclosed_0 = _coconut_case_item_11[0]  # pyright: ignore[reportGeneralTypeIssues]  #258 (line in Coconut source)
            _coconut_case_done_0 = _coconut_case_item_11[1]  # pyright: ignore[reportGeneralTypeIssues]  #258 (line in Coconut source)
            _coconut_case_name_7 = _coconut.data_fields_tuple(_coconut.fields_of(TagOpen)(tag))[0]  #258 (line in Coconut source)
            _coconut_case_tag_4 = tag  #258 (line in Coconut source)
            return ((_coconut_case_name_7, _coconut_case_unclosed_0), _with(_coconut_case_done_0, [_coconut_case_tag_4,]))  #259 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #260 (line in Coconut source)
        _coconut_case_item_12 = state  #260 (line in Coconut source)
        if _coconut.isinstance(tag, TagClose) and _coconut.bool():  #260 (line in Coconut source)
            _coconut_case_tag_5 = _coconut_sentinel  #260 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence)  #260 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 2  #260 (line in Coconut source)
            _coconut_case_item_13 = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #260 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_13, (_coconut.str, _coconut.bytes))  #260 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 2  #260 (line in Coconut source)
            _coconut_case_item_14 = _coconut.data_fields_tuple(_coconut.fields_of(TagClose)(tag))[0]  #260 (line in Coconut source)
            _coconut_case_name_8 = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #260 (line in Coconut source)
            _coconut_case_unclosed_1 = _coconut_case_item_13[1]  # pyright: ignore[reportGeneralTypeIssues]  #260 (line in Coconut source)
            _coconut_case_done_1 = _coconut_case_item_12[1]  # pyright: ignore[reportGeneralTypeIssues]  #260 (line in Coconut source)
            return (_coconut_case_unclosed_1, _with(_coconut_case_done_1, [_coconut_case_tag_5,]))  #261 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #262 (line in Coconut source)
        _coconut_case_item_15 = state  #262 (line in Coconut source)
        if _coconut.isinstance(tag, TagClose) and _coconut.bool():  #262 (line in Coconut source)
            _coconut_case_tag_6 = _coconut_sentinel  #262 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, _coconut.abc.Sequence)  #262 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_15) == 2  #262 (line in Coconut source)
            _coconut_case_item_16 = _coconut_case_item_15[0]  # pyright: ignore[reportGeneralTypeIssues]  #262 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_16, (_coconut.str, _coconut.bytes))  #262 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 2  #262 (line in Coconut source)
            opened = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #262 (line in Coconut source)
            _coconut_case_unclosed_2 = _coconut_case_item_16[1]  # pyright: ignore[reportGeneralTypeIssues]  #262 (line in Coconut source)
            _coconut_case_done_2 = _coconut_case_item_15[1]  # pyright: ignore[reportGeneralTypeIssues]  #262 (line in Coconut source)
            if opened in _VOID:  #262 (line in Coconut source)
                return _balance((_coconut_case_unclosed_2, _coconut_case_done_2), _coconut_case_tag_6)  #263 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #264 (line in Coconut source)
        _coconut_case_item_17 = state  #264 (line in Coconut source)
        if _coconut.isinstance(tag, TagClose) and _coconut.bool():  #264 (line in Coconut source)
            _coconut_case_unclosed_3 = _coconut_case_tag_7 = _coconut_sentinel  #264 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, _coconut.abc.Sequence)  #264 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_17) == 2  #264 (line in Coconut source)
            _coconut_case_done_3 = _coconut_case_item_17[1]  # pyright: ignore[reportGeneralTypeIssues]  #264 (line in Coconut source)
            _coconut_case_name_9 = _coconut.data_fields_tuple(_coconut.fields_of(TagClose)(tag))[0]  #264 (line in Coconut source)
            return (_coconut_case_unclosed_3, _with(_coconut_case_done_3, [TagOpen(_coconut_case_name_9, []), _coconut_case_tag_7]))  #265 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #266 (line in Coconut source)
        if _coconut.isinstance(state, _coconut.abc.Sequence) and _coconut.len(state) == 2:  #266 (line in Coconut source)
            _coconut_case_unclosed_4 = _coconut_case_tag_8 = _coconut_sentinel  #266 (line in Coconut source)
            _coconut_case_done_4 = state[1]  # pyright: ignore[reportGeneralTypeIssues]  #266 (line in Coconut source)
            return (_coconut_case_unclosed_4, _with(_coconut_case_done_4, [_coconut_case_tag_8,]))  #266 (line in Coconut source)


        raise _coconut.NotImplementedError  #256 (line in Coconut source)
else:  #256 (line in Coconut source)
    @_coconut_tco  #256 (line in Coconut source)
    @_coconut_match_params('1 state, tag', {"state": '(_coconut.typing.Tuple[T.Any, T.List[Tags]])', "tag": 'Tag[str]', "return": '(_coconut.typing.Tuple[T.Any, T.List[Tags]])'})  #256 (line in Coconut source)
    def _balance(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #256 (line in Coconut source)

        while True:  #256 (line in Coconut source)
            _coconut_match_check_3 = False  # type: _coconut.bool  #256 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #256 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #256 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #256 (line in Coconut source)
            if not _coconut_match_check_3:  #258 (line in Coconut source)
                if not TYPE_CHECKING:  #258 (line in Coconut source)
                    _coconut_case_fact_2 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if 1 <= _coconut_match_args_len <= 2 else -1  #258 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #258 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #258 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tag" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_args[0]  #258 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tag")  #258 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_24, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_24) == 2) and (_coconut.isinstance(_coconut_match_temp_25, TagOpen if TYPE_CHECKING or _coconut_type(TagOpen) is _coconut_type else _coconut_checkable(TagOpen))):  #258 (line in Coconut source)
                            _coconut_match_set_name_unclosed = _coconut_match_temp_24[0]  #258 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_24[1]  #258 (line in Coconut source)
                            _coconut_match_set_name_tag = _coconut_match_temp_25  #258 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #258 (line in Coconut source)
                            if _coconut_match_temp_26 is not None:  #258 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_26[0]  #258 (line in Coconut source)
                                if not _coconut_match_kwargs:  #258 (line in Coconut source)
                                    _coconut_match_check_3 = True  #258 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #258 (line in Coconut source)
                                _coconut_match_check_3 = None  #258 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_25, TagOpen, 'TagOpen', 2, ())  #258 (line in Coconut source)
                    if _coconut_match_check_3:  #258 (line in Coconut source)
                        unclosed = _coconut_match_set_name_unclosed  #258 (line in Coconut source)
                        done = _coconut_match_set_name_done  #258 (line in Coconut source)
                        tag = _coconut_match_set_name_tag  #258 (line in Coconut source)
                        name = _coconut_match_set_name_name  #258 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #258 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((unclosed, done), TagOpen(name, _) as tag)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #258 (line in Coconut source)

                        return ((name, unclosed), _with(done, [tag,]))  #259 (line in Coconut source)

            if not _coconut_match_check_3:  #260 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #260 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #260 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tag" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_args[0]  #260 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tag")  #260 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_27, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_27) == 2) and (_coconut.isinstance(_coconut_match_temp_28, TagClose if TYPE_CHECKING or _coconut_type(TagClose) is _coconut_type else _coconut_checkable(TagClose))):  #260 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_temp_27[0]  #260 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_27[1]  #260 (line in Coconut source)
                            _coconut_match_set_name_tag = _coconut_match_temp_28  #260 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_29, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_29) == 2) and (_coconut_match_temp_30 is not None):  #260 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_29[0]  #260 (line in Coconut source)
                                _coconut_match_set_name_unclosed = _coconut_match_temp_29[1]  #260 (line in Coconut source)
                                name = _coconut_match_set_name_name  #260 (line in Coconut source)
                                if _coconut_match_temp_30[0] == name:  #260 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #260 (line in Coconut source)
                                        _coconut_match_check_3 = True  #260 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #260 (line in Coconut source)
                                _coconut_match_check_3 = None  #260 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_28, TagClose, 'TagClose', 1, ())  #260 (line in Coconut source)
                    if _coconut_match_check_3:  #260 (line in Coconut source)
                        name = _coconut_match_set_name_name  #260 (line in Coconut source)
                        unclosed = _coconut_match_set_name_unclosed  #260 (line in Coconut source)
                        done = _coconut_match_set_name_done  #260 (line in Coconut source)
                        tag = _coconut_match_set_name_tag  #260 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #260 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(((name, unclosed), done), TagClose(==name) as tag)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #260 (line in Coconut source)

                        return (unclosed, _with(done, [tag,]))  #261 (line in Coconut source)

            if not _coconut_match_check_3:  #262 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #262 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #262 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tag" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_args[0]  #262 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tag")  #262 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_31, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_31) == 2) and (_coconut.isinstance(_coconut_match_temp_32, TagClose if TYPE_CHECKING or _coconut_type(TagClose) is _coconut_type else _coconut_checkable(TagClose))):  #262 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_temp_31[0]  #262 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_31[1]  #262 (line in Coconut source)
                            _coconut_match_set_name_tag = _coconut_match_temp_32  #262 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #262 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_33, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_33) == 2) and (_coconut_match_temp_34 is not None):  #262 (line in Coconut source)
                                _coconut_match_set_name_opened = _coconut_match_temp_33[0]  #262 (line in Coconut source)
                                _coconut_match_set_name_unclosed = _coconut_match_temp_33[1]  #262 (line in Coconut source)
                                if not _coconut_match_kwargs:  #262 (line in Coconut source)
                                    _coconut_match_check_3 = True  #262 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #262 (line in Coconut source)
                                _coconut_match_check_3 = None  #262 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_32, TagClose, 'TagClose', 1, ())  #262 (line in Coconut source)
                    if _coconut_match_check_3:  #262 (line in Coconut source)
                        opened = _coconut_match_set_name_opened  #262 (line in Coconut source)
                        unclosed = _coconut_match_set_name_unclosed  #262 (line in Coconut source)
                        done = _coconut_match_set_name_done  #262 (line in Coconut source)
                        tag = _coconut_match_set_name_tag  #262 (line in Coconut source)
                        if opened in _VOID:  #262 (line in Coconut source)
                            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #262 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(((opened, unclosed), done), TagClose(_) as tag if opened in _VOID)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #262 (line in Coconut source)

                            try:  #263 (line in Coconut source)
                                _coconut_tre_check_0 = _balance is _coconut_recursive_func_0  #263 (line in Coconut source)
                            except _coconut.NameError:  #263 (line in Coconut source)
                                _coconut_tre_check_0 = False  #263 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_tre_check_0:  #263 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = ((unclosed, done), tag,), {}  #263 (line in Coconut source)
                                continue  #263 (line in Coconut source)
                            else:  #263 (line in Coconut source)
                                return _coconut_tail_call_of(_balance)((unclosed, done), tag)  #263 (line in Coconut source)

                        else:  #262 (line in Coconut source)
                            _coconut_match_check_3 = False  #262 (line in Coconut source)
                            if not TYPE_CHECKING:  #262 (line in Coconut source)
                                _coconut_case_fact_2 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if 1 <= _coconut_match_args_len <= 2 else -1  #262 (line in Coconut source)

            if not _coconut_match_check_3:  #264 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #264 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #264 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tag" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_args[0]  #264 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tag")  #264 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_35, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_35) == 2) and (_coconut.isinstance(_coconut_match_temp_36, TagClose if TYPE_CHECKING or _coconut_type(TagClose) is _coconut_type else _coconut_checkable(TagClose))):  #264 (line in Coconut source)
                            _coconut_match_set_name_unclosed = _coconut_match_temp_35[0]  #264 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_35[1]  #264 (line in Coconut source)
                            _coconut_match_set_name_tag = _coconut_match_temp_36  #264 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #264 (line in Coconut source)
                            if _coconut_match_temp_37 is not None:  #264 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_37[0]  #264 (line in Coconut source)
                                if not _coconut_match_kwargs:  #264 (line in Coconut source)
                                    _coconut_match_check_3 = True  #264 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #264 (line in Coconut source)
                                _coconut_match_check_3 = None  #264 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_36, TagClose, 'TagClose', 1, ())  #264 (line in Coconut source)
                    if _coconut_match_check_3:  #264 (line in Coconut source)
                        unclosed = _coconut_match_set_name_unclosed  #264 (line in Coconut source)
                        done = _coconut_match_set_name_done  #264 (line in Coconut source)
                        tag = _coconut_match_set_name_tag  #264 (line in Coconut source)
                        name = _coconut_match_set_name_name  #264 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #264 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((unclosed, done), TagClose(name) as tag)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #264 (line in Coconut source)

                        return (unclosed, _with(done, [TagOpen(name, []), tag]))  #265 (line in Coconut source)

            if not _coconut_match_check_3:  #266 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #266 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #266 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tag" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_args[0]  #266 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tag")  #266 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_38) == 2):  #266 (line in Coconut source)
                            _coconut_match_set_name_unclosed = _coconut_match_temp_38[0]  #266 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_38[1]  #266 (line in Coconut source)
                            _coconut_match_set_name_tag = _coconut_match_temp_39  #266 (line in Coconut source)
                            if not _coconut_match_kwargs:  #266 (line in Coconut source)
                                _coconut_match_check_3 = True  #266 (line in Coconut source)
                    if _coconut_match_check_3:  #266 (line in Coconut source)
                        unclosed = _coconut_match_set_name_unclosed  #266 (line in Coconut source)
                        done = _coconut_match_set_name_done  #266 (line in Coconut source)
                        tag = _coconut_match_set_name_tag  #266 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #266 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((unclosed, done), tag)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #266 (line in Coconut source)

                        return (unclosed, _with(done, [tag,]))  #266 (line in Coconut source)



            if not _coconut_match_check_3:  #256 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _balance', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #256 (line in Coconut source)
            return None  #256 (line in Coconut source)

    _coconut_recursive_func_0 = _balance  #256 (line in Coconut source)



def _with(done: T.List[Tags], tags: Tags) -> T.List[Tags]:  #269 (line in Coconut source)
    done.append(tags)  # NOQA (only balanceTags has this list, so that it takes linear time)  #270 (line in Coconut source)
    return done  #271 (line in Coconut source)


# HTML as text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #269 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def filterTags(func: _coconut.typing.Callable[[Tags], Tags], html: str) -> str:  #277 (line in Coconut source)
    """
    filterTags :: ([Tag Text] -> [Tag Text]) -> Text -> Text
    -- HTML with a function of its tags applied to it, such as one made from
    --  safeTags, clearTags, and balanceTags:
    --      filterTags(clearTags ..> safeTags, html) == sanitize(html)
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of((renderTagsOptions))(  #284 (line in Coconut source)
            renderOptions._replace(optEscape=ident, optMinimize=(_coconut_complex_partial(_coconut_in, {1: _VOID}, 2, ()))),  #289 (line in Coconut source)
        (func)(  #287 (line in Coconut source)
        (canonicalizeTags)(  #286 (line in Coconut source)
        parseTagsOptions(parseOptionsEntities(const(nothing)), html))))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterTags)  #277 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def sanitizeXSS(html: str) -> str:  #294 (line in Coconut source)
    """
    sanitizeXSS :: Text -> Text
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(filterTags)(_coconut_base_compose(clearTags, (safeTags, 0, False)), html)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sanitizeXSS)  #294 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def sanitize(html: str) -> str:  #301 (line in Coconut source)
    """
    sanitize :: Text -> Text
    -- HTML without anything that could run a script
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(sanitizeXSS)(html)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sanitize)  #301 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def sanitizeBalance(html: str) -> str:  #309 (line in Coconut source)
    """
    sanitizeBalance :: Text -> Text
    -- sanitize, and closes what's left open, so that it can't change how the
    --  rest of a page looks
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(filterTags)(_coconut_base_compose(clearTags, (safeTags, 0, False), (balanceTags, 0, False)), html)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sanitizeBalance)  #309 (line in Coconut source)


__all__ = [  #318 (line in Coconut source)
    "sanitize",  #319 (line in Coconut source)
    "sanitizeBalance",  #320 (line in Coconut source)
    "sanitizeXSS",  #321 (line in Coconut source)
    "filterTags",  #322 (line in Coconut source)
    "safeTags",  #323 (line in Coconut source)
    "safeTagsCustom",  #324 (line in Coconut source)
    "clearTags",  #325 (line in Coconut source)
    "clearTagsCustom",  #326 (line in Coconut source)
    "balanceTags",  #327 (line in Coconut source)
    "safeTagName",  #328 (line in Coconut source)
    "sanitizeAttribute",  #329 (line in Coconut source)
    "sanitaryURI"]  #330 (line in Coconut source)
