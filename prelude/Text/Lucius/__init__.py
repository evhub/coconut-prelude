#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x381d9ed2

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Text/Lucius/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Lucius (the shakespeare package): CSS templates, with nested blocks,
variables, and mixins.

    lucius('''
        @dark: #222;
        .menu {
            background: #{dark};
            a {
                color: #{linkColor};
                &:hover { background-image: url(@{StaticR "a.png"}); }
            }
            ^{rounded "4px"}
        }
    ''', locals(), globals())

The blocks inside of .menu turn into .menu a and .menu a:hover. rounded is a
Mixin, or here a function that makes one with luciusMixin: attributes and blocks
to put into any block. Its attributes come after the block's own, unless it's
made with Text.Lucius.Ordered, where they stay where they are.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #23 (line in Coconut source)

from prelude.base.types import Either  #25 (line in Coconut source)
from prelude.Text.Internal.Css import Css  #26 (line in Coconut source)
from prelude.Text.Internal.Css import CssUrl  #26 (line in Coconut source)
from prelude.Text.Internal.Css import toCss  #26 (line in Coconut source)
from prelude.Text.Internal.Css import renderCss  #26 (line in Coconut source)
from prelude.Text.Internal.Css import Mixin  #26 (line in Coconut source)
from prelude.Text.Internal.Css import TopLevelResolved  #26 (line in Coconut source)
from prelude.Text.Internal.Css import TopLevelUnresolved  #26 (line in Coconut source)
from prelude.Text.Internal.CssCommon import renderCssUrl  #35 (line in Coconut source)
from prelude.Text.Internal.CssCommon import Color  #35 (line in Coconut source)
from prelude.Text.Internal.CssCommon import colorRed  #35 (line in Coconut source)
from prelude.Text.Internal.CssCommon import colorBlack  #35 (line in Coconut source)
from prelude.Text.Internal.CssCommon import mkSize  #35 (line in Coconut source)
from prelude.Text.Internal.CssCommon import AbsoluteUnit  #35 (line in Coconut source)
from prelude.Text.Internal.CssCommon import Centimeter  #35 (line in Coconut source)
from prelude.Text.Internal.CssCommon import Inch  #35 (line in Coconut source)
from prelude.Text.Internal.CssCommon import Millimeter  #35 (line in Coconut source)
from prelude.Text.Internal.CssCommon import Pica  #35 (line in Coconut source)
from prelude.Text.Internal.CssCommon import Point  #35 (line in Coconut source)
from prelude.Text.Internal.CssCommon import AbsoluteSize  #35 (line in Coconut source)
from prelude.Text.Internal.CssCommon import absoluteSize  #35 (line in Coconut source)
from prelude.Text.Internal.CssCommon import EmSize  #35 (line in Coconut source)
from prelude.Text.Internal.CssCommon import ExSize  #35 (line in Coconut source)
from prelude.Text.Internal.CssCommon import PercentageSize  #35 (line in Coconut source)
from prelude.Text.Internal.CssCommon import percentageSize  #35 (line in Coconut source)
from prelude.Text.Internal.CssCommon import PixelSize  #35 (line in Coconut source)
from prelude.Text.Internal.Lucius import css_from_string  #55 (line in Coconut source)
from prelude.Text.Internal.Lucius import css_reloading  #55 (line in Coconut source)
from prelude.Text.Internal.Lucius import css_used  #55 (line in Coconut source)
from prelude.Text.Internal.Lucius import mixin_from_string  #55 (line in Coconut source)
from prelude.Text.Internal.Lucius import css_runtime  #55 (line in Coconut source)
from prelude.Text.Internal.Lucius import css_runtime_rendered  #55 (line in Coconut source)
from prelude.Text.Internal.Lucius import RTNames  #55 (line in Coconut source)
from prelude.Text.Internal.Lucius import RTValue  #55 (line in Coconut source)
from prelude.Text.Internal.Lucius import RTVMixin  #55 (line in Coconut source)
from prelude.Text.Internal.Lucius import RTVRaw  #55 (line in Coconut source)
from prelude.Text.Internal.Lucius import parseTopLevels as _parseTopLevels  #55 (line in Coconut source)
from prelude.Text.Internal.Lucius import Unordered  #55 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #69 (line in Coconut source)
from prelude.Text.Shakespeare import VarType  #70 (line in Coconut source)
from prelude.Text.Shakespeare.Base import Deref  #71 (line in Coconut source)
from prelude.Text.Shakespeare.Base import Scope  #71 (line in Coconut source)
from prelude.Text.Shakespeare.Base import read_template  #71 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def lucius(s: str, /, *scopes: Scope, **names: T.Any) -> CssUrl[T.Any]:  #74 (line in Coconut source)
    """
    lucius :: QuasiQuoter
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(css_from_string)(Unordered(), s, scopes, names)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lucius)  #74 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def luciusFile(path: str, /, *scopes: Scope, **names: T.Any) -> CssUrl[T.Any]:  #81 (line in Coconut source)
    """
    luciusFile :: FilePath -> Q Exp
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(css_from_string)(Unordered(), read_template(path), scopes, names)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(luciusFile)  #81 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def luciusFileReload(path: str, /, *scopes: Scope, **names: T.Any) -> CssUrl[T.Any]:  #88 (line in Coconut source)
    """
    luciusFileReload :: FilePath -> Q Exp
    -- reads the file each time it's rendered, and keeps the result readable
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(css_reloading)(Unordered(), ident, path, scopes, names)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(luciusFileReload)  #88 (line in Coconut source)


luciusFileDebug = luciusFileReload  #96 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def luciusMixin(s: str, /, *scopes: Scope, **names: T.Any) -> Mixin:  #99 (line in Coconut source)
    """
    luciusMixin :: QuasiQuoter
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(mixin_from_string)(Unordered(), s, scopes, names)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(luciusMixin)  #99 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def luciusUsedIdentifiers(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Deref, VarType])]:  #106 (line in Coconut source)
    """
    luciusUsedIdentifiers :: String -> [(Deref, VarType)]
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(css_used)(Unordered(), s)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(luciusUsedIdentifiers)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def parseTopLevels() -> Parsec[_coconut.typing.Sequence[TopLevelUnresolved]]:  #113 (line in Coconut source)
    """
    parseTopLevels :: Parser [TopLevel]
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(_parseTopLevels)(Unordered())  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTopLevels)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def luciusRT(s: str, names: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> Either[str, str]:  #120 (line in Coconut source)
    """
    luciusRT :: TL.Text -> [(Text, Text)] -> Either String TL.Text
    -- a template from anywhere, which can only use the names it's given
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(css_runtime_rendered)(Unordered(), s, False, [(k, RTVRaw(v)) for k, v in names])  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(luciusRT)  #120 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def luciusRT_(  #128 (line in Coconut source)
    s: str) -> Either[str, _coconut.typing.Callable[[_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]], Either[str, _coconut.typing.Sequence[TopLevelResolved]]]]:  #129 (line in Coconut source)
    """
    luciusRT' :: TL.Text -> Either String ([(Text, Text)] -> Either String [TopLevel])
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(css_runtime(Unordered(), s).__fmap__)(  #134 (line in Coconut source)
        lambda run: lambda names: run([(k, RTVRaw(v)) for k, v in names]))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(luciusRT_)  #128 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def luciusRTMinified(s: str, names: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> Either[str, str]:  #139 (line in Coconut source)
    """
    luciusRTMinified :: TL.Text -> [(Text, Text)] -> Either String TL.Text
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(css_runtime_rendered)(Unordered(), s, True, [(k, RTVRaw(v)) for k, v in names])  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(luciusRTMinified)  #139 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def luciusRTMixin(s: str, minify: bool, names: RTNames) -> Either[str, str]:  #146 (line in Coconut source)
    """
    luciusRTMixin :: TL.Text -> Bool -> [(Text, RTValue)] -> Either String TL.Text
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(css_runtime_rendered)(Unordered(), s, minify, names)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(luciusRTMixin)  #146 (line in Coconut source)


__all__ = [  #153 (line in Coconut source)
    "lucius",  #154 (line in Coconut source)
    "luciusFile",  #155 (line in Coconut source)
    "luciusFileDebug",  #156 (line in Coconut source)
    "luciusFileReload",  #157 (line in Coconut source)
    "luciusMixin",  #158 (line in Coconut source)
    "luciusUsedIdentifiers",  #159 (line in Coconut source)
    "luciusRT",  #160 (line in Coconut source)
    "luciusRT_",  #161 (line in Coconut source)
    "luciusRTMinified",  #162 (line in Coconut source)
    "luciusRTMixin",  #163 (line in Coconut source)
    "RTValue",  #164 (line in Coconut source)
    "RTVRaw",  #165 (line in Coconut source)
    "RTVMixin",  #166 (line in Coconut source)
    "parseTopLevels",  #167 (line in Coconut source)
    "Css",  #168 (line in Coconut source)
    "CssUrl",  #169 (line in Coconut source)
    "toCss",  #170 (line in Coconut source)
    "renderCss",  #171 (line in Coconut source)
    "renderCssUrl",  #172 (line in Coconut source)
    "Color",  #173 (line in Coconut source)
    "colorRed",  #174 (line in Coconut source)
    "colorBlack",  #175 (line in Coconut source)
    "mkSize",  #176 (line in Coconut source)
    "AbsoluteUnit",  #177 (line in Coconut source)
    "Centimeter",  #178 (line in Coconut source)
    "Inch",  #179 (line in Coconut source)
    "Millimeter",  #180 (line in Coconut source)
    "Pica",  #181 (line in Coconut source)
    "Point",  #182 (line in Coconut source)
    "AbsoluteSize",  #183 (line in Coconut source)
    "absoluteSize",  #184 (line in Coconut source)
    "EmSize",  #185 (line in Coconut source)
    "ExSize",  #186 (line in Coconut source)
    "PercentageSize",  #187 (line in Coconut source)
    "percentageSize",  #188 (line in Coconut source)
    "PixelSize",  #189 (line in Coconut source)
    "Mixin"]  #190 (line in Coconut source)
