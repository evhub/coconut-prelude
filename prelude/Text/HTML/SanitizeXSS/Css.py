#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x14620f48

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Text/HTML/SanitizeXSS/Css.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.HTML.SanitizeXSS.Css (from the xss-sanitize package): a style attribute
without anything that could do harm.

    sanitizeCSS("color: red; behavior: url(evil.htc)") == "color:red"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import re as _re  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #13 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #13 (line in Coconut source)
from prelude.base.operators import _coconut_op_U24_U3e  #13 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import either  #14 (line in Coconut source)
from prelude.Data.Attoparsec.Text import char  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import digit  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import many_  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import many1  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import option  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import Parser  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import parseOnly  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import skip  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import skipSpace  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import string  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import takeText  #15 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import toLazyText  #28 (line in Coconut source)
from prelude.Text.CSS.Parse import parseAttrs  #29 (line in Coconut source)
from prelude.Text.CSS.Render import renderAttrs  #30 (line in Coconut source)

#: properties that can have any value
_PROPERTIES: T.FrozenSet[str] = _coconut.frozenset([*"""
    azimuth background-color border-bottom-color border-collapse border-color
    border-left-color border-right-color border-top-color clear color cursor
    direction display elevation float font font-family font-size font-style
    font-variant font-weight height letter-spacing line-height max-height max-width
    overflow pause pause-after pause-before pitch pitch-range richness speak
    speak-header speak-numeral speak-punctuation speech-rate stress text-align
    text-decoration text-indent unicode-bidi vertical-align voice-family volume
    white-space width
""".split()])  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)

#: what starts the names of properties whose values are checked
_UNIT_PROPERTIES: T.FrozenSet[str] = _coconut.frozenset([*"""
    background border margin padding
""".split()])  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)

#: words that those can have
_KEYWORDS: T.FrozenSet[str] = _coconut.frozenset([*"""
    auto aqua black block blue bold both bottom brown center collapse dashed dotted
    fuchsia gray green !important italic left lime maroon medium none navy normal
    nowrap olive pointer purple red right solid silver teal top transparent
    underline white yellow
""".split()])  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)

_UNITS = _coconut.frozenset(["cm", "em", "ex", "in", "mm", "pc", "pt", "px", "%", ",", "\\"])  #57 (line in Coconut source)

#: properties of SVG
_SVG_PROPERTIES: T.FrozenSet[str] = _coconut.frozenset([*"""
    fill fill-opacity fill-rule stroke stroke-width stroke-linecap stroke-linejoin
    stroke-opacity
""".split()])  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def sanitizeCSS(css: str) -> str:  #66 (line in Coconut source)
    """
    sanitizeCSS :: Text -> Text
    """  #69 (line in Coconut source)
    attrs = [  #70 (line in Coconut source)
        (name, value)  #71 (line in Coconut source)
        for name, with_urls in either(const([]), ident, parseAttrs(css))  #72 (line in Coconut source)
        for value in [_without_urls(with_urls),]  #73 (line in Coconut source)
        if name and value and _is_sanitary(name, value)]  #74 (line in Coconut source)
    return _coconut_tail_call_of(toLazyText)(renderAttrs(attrs))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sanitizeCSS)  #66 (line in Coconut source)


_url = _re.compile(r"url\s*\([^)]*(\)|$)", _re.IGNORECASE)  #79 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def _without_urls(value: str) -> str:  #82 (line in Coconut source)
    """
    A value without any url(...), nor those that taking one out makes. It's
    stricter than Haskell's: URL(...), one that isn't closed, which browsers
    close, and one after the word url go too, and so does all of a value that
    could have one written with escapes.
    """  #88 (line in Coconut source)
    while True:  #82 (line in Coconut source)
        if "\\" in value and "(" in value:  #89 (line in Coconut source)
            return ""  #90 (line in Coconut source)
        without = _url.sub("", value)  #91 (line in Coconut source)
        if without == value:  #92 (line in Coconut source)
            return value  #92 (line in Coconut source)
        try:  #92 (line in Coconut source)
            _coconut_tre_check_0 = _without_urls is _coconut_recursive_func_0  #92 (line in Coconut source)
        except _coconut.NameError:  #92 (line in Coconut source)
            _coconut_tre_check_0 = False  #92 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #92 (line in Coconut source)
            (value,) = (without,)  #92 (line in Coconut source)
            continue  #92 (line in Coconut source)
        else:  #92 (line in Coconut source)
            return _coconut_tail_call_of(_without_urls)(without)  #92 (line in Coconut source)
        return None  #82 (line in Coconut source)


_coconut_recursive_func_0 = _without_urls  #82 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_urls)  #82 (line in Coconut source)


def _is_sanitary(name: str, value: str) -> bool:  #95 (line in Coconut source)
    return (name in _PROPERTIES  #96 (line in Coconut source)
        or name in _SVG_PROPERTIES  #97 (line in Coconut source)
        or name.partition("-")[0] in _UNIT_PROPERTIES  #98 (line in Coconut source)
        and all(map(allowedCssAttributeValue, value.split())))  #99 (line in Coconut source)


# The values of borders, backgrounds, margins, and padding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_sanitary)  #95 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def _maybe_skip(pred: _coconut.typing.Callable[[str], bool]) -> Parser[Unit]:  #106 (line in Coconut source)
    return _coconut_tail_call_of(option)((), skip(pred))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_skip)  #106 (line in Coconut source)


_percent: Parser[Unit] = _maybe_skip((_coconut_complex_partial(_coconut.operator.eq, {1: "%"}, 2, ())))  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)

_rgb: Parser[bool] = ((_coconut_op_U24_U3e)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(  #111 (line in Coconut source)
    string("rgb("),  #112 (line in Coconut source)
    many1(digit)),  #113 (line in Coconut source)
    _percent),  #114 (line in Coconut source)
    char(",")),  #115 (line in Coconut source)
    many_(digit)),  #116 (line in Coconut source)
    _percent),  #117 (line in Coconut source)
    char(",")),  #118 (line in Coconut source)
    many_(digit)),  #119 (line in Coconut source)
    _percent),  #120 (line in Coconut source)
    char(")")), True))  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)

_hex: Parser[bool] = ((_coconut_op_U2a_U3e)(char("#"), takeText)).__fmap__(  #125 (line in Coconut source)
    lambda digits: all((c in "0123456789abcdef" for c in digits)))  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)


@do  #130 (line in Coconut source)
@_coconut_lazy_annotated  #131 (line in Coconut source)
async def _with_unit() -> Parser[bool]:  #131 (line in Coconut source)
    is_digit = (_coconut_complex_partial(_coconut_in, {1: "0123456789"}, 2, ()))  #132 (line in Coconut source)
    await skip(is_digit)  #133 (line in Coconut source)
    await _maybe_skip(is_digit)  #134 (line in Coconut source)
    await _maybe_skip((_coconut_complex_partial(_coconut.operator.eq, {1: "."}, 2, ())))  #135 (line in Coconut source)
    await _maybe_skip(is_digit)  #136 (line in Coconut source)
    await _maybe_skip(is_digit)  #137 (line in Coconut source)
    await skipSpace  #138 (line in Coconut source)
    unit = await takeText  #139 (line in Coconut source)
    return pure(not unit or unit in _UNITS)  #140 (line in Coconut source)



_allowed: Parser[bool] = (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(_rgb, _hex), _with_unit())  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)


def allowedCssAttributeValue(value: str) -> bool:  #146 (line in Coconut source)
    """
    allowedCssAttributeValue :: Text -> Bool
    -- whether a word is a color, a length, or one of the words that are known
    """  #150 (line in Coconut source)
    return value in _KEYWORDS or parseOnly(_allowed, value) == Right(True)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allowedCssAttributeValue)  #146 (line in Coconut source)


__all__ = [  #154 (line in Coconut source)
    "allowedCssAttributeValue",  #155 (line in Coconut source)
    "sanitizeCSS"]  #156 (line in Coconut source)
