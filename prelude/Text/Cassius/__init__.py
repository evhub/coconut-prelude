#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x65327dd6

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Text/Cassius/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Cassius (the shakespeare package): CSS templates like Text.Lucius, with
indentation in place of braces and semicolons.

    cassius('''
        .menu
            background: #{dark}
            a:hover
                color: #{linkColor}
            ^{rounded "4px"}
    ''', locals(), globals())
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.Text.IndentToBrace import i2b  #16 (line in Coconut source)
from prelude.Text.Internal.Css import Css  #17 (line in Coconut source)
from prelude.Text.Internal.Css import CssUrl  #17 (line in Coconut source)
from prelude.Text.Internal.Css import toCss  #17 (line in Coconut source)
from prelude.Text.Internal.Css import renderCss  #17 (line in Coconut source)
from prelude.Text.Internal.Css import Mixin  #17 (line in Coconut source)
from prelude.Text.Internal.CssCommon import renderCssUrl  #18 (line in Coconut source)
from prelude.Text.Internal.CssCommon import Color  #18 (line in Coconut source)
from prelude.Text.Internal.CssCommon import colorRed  #18 (line in Coconut source)
from prelude.Text.Internal.CssCommon import colorBlack  #18 (line in Coconut source)
from prelude.Text.Internal.CssCommon import mkSize  #18 (line in Coconut source)
from prelude.Text.Internal.CssCommon import AbsoluteUnit  #18 (line in Coconut source)
from prelude.Text.Internal.CssCommon import Centimeter  #18 (line in Coconut source)
from prelude.Text.Internal.CssCommon import Inch  #18 (line in Coconut source)
from prelude.Text.Internal.CssCommon import Millimeter  #18 (line in Coconut source)
from prelude.Text.Internal.CssCommon import Pica  #18 (line in Coconut source)
from prelude.Text.Internal.CssCommon import Point  #18 (line in Coconut source)
from prelude.Text.Internal.CssCommon import AbsoluteSize  #18 (line in Coconut source)
from prelude.Text.Internal.CssCommon import absoluteSize  #18 (line in Coconut source)
from prelude.Text.Internal.CssCommon import EmSize  #18 (line in Coconut source)
from prelude.Text.Internal.CssCommon import ExSize  #18 (line in Coconut source)
from prelude.Text.Internal.CssCommon import PercentageSize  #18 (line in Coconut source)
from prelude.Text.Internal.CssCommon import percentageSize  #18 (line in Coconut source)
from prelude.Text.Internal.CssCommon import PixelSize  #18 (line in Coconut source)
from prelude.Text.Internal.Lucius import css_from_string  #38 (line in Coconut source)
from prelude.Text.Internal.Lucius import css_reloading  #38 (line in Coconut source)
from prelude.Text.Internal.Lucius import css_used  #38 (line in Coconut source)
from prelude.Text.Internal.Lucius import mixin_from_string  #38 (line in Coconut source)
from prelude.Text.Internal.Lucius import i2b_mixin  #38 (line in Coconut source)
from prelude.Text.Internal.Lucius import Unordered  #38 (line in Coconut source)
from prelude.Text.Shakespeare import VarType  #46 (line in Coconut source)
from prelude.Text.Shakespeare.Base import Deref  #47 (line in Coconut source)
from prelude.Text.Shakespeare.Base import Scope  #47 (line in Coconut source)
from prelude.Text.Shakespeare.Base import read_template  #47 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def cassius(s: str, /, *scopes: Scope, **names: T.Any) -> CssUrl[T.Any]:  #50 (line in Coconut source)
    """
    cassius :: QuasiQuoter
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(css_from_string)(Unordered(), i2b(s), scopes, names)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cassius)  #50 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def cassiusFile(path: str, /, *scopes: Scope, **names: T.Any) -> CssUrl[T.Any]:  #57 (line in Coconut source)
    """
    cassiusFile :: FilePath -> Q Exp
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(css_from_string)(Unordered(), i2b(read_template(path)), scopes, names)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cassiusFile)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def cassiusFileReload(path: str, /, *scopes: Scope, **names: T.Any) -> CssUrl[T.Any]:  #64 (line in Coconut source)
    """
    cassiusFileReload :: FilePath -> Q Exp
    -- reads the file each time it's rendered, and keeps the result readable
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(css_reloading)(Unordered(), i2b, path, scopes, names)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cassiusFileReload)  #64 (line in Coconut source)


cassiusFileDebug = cassiusFileReload  #72 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def cassiusMixin(s: str, /, *scopes: Scope, **names: T.Any) -> Mixin:  #75 (line in Coconut source)
    """
    cassiusMixin :: QuasiQuoter
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(mixin_from_string)(Unordered(), i2b_mixin(s), scopes, names)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cassiusMixin)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def cassiusUsedIdentifiers(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Deref, VarType])]:  #82 (line in Coconut source)
    """
    cassiusUsedIdentifiers :: String -> [(Deref, VarType)]
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(css_used)(Unordered(), i2b(s))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cassiusUsedIdentifiers)  #82 (line in Coconut source)


__all__ = [  #89 (line in Coconut source)
    "cassius",  #90 (line in Coconut source)
    "cassiusFile",  #91 (line in Coconut source)
    "cassiusFileDebug",  #92 (line in Coconut source)
    "cassiusFileReload",  #93 (line in Coconut source)
    "cassiusMixin",  #94 (line in Coconut source)
    "cassiusUsedIdentifiers",  #95 (line in Coconut source)
    "Css",  #96 (line in Coconut source)
    "CssUrl",  #97 (line in Coconut source)
    "toCss",  #98 (line in Coconut source)
    "renderCss",  #99 (line in Coconut source)
    "renderCssUrl",  #100 (line in Coconut source)
    "Color",  #101 (line in Coconut source)
    "colorRed",  #102 (line in Coconut source)
    "colorBlack",  #103 (line in Coconut source)
    "mkSize",  #104 (line in Coconut source)
    "AbsoluteUnit",  #105 (line in Coconut source)
    "Centimeter",  #106 (line in Coconut source)
    "Inch",  #107 (line in Coconut source)
    "Millimeter",  #108 (line in Coconut source)
    "Pica",  #109 (line in Coconut source)
    "Point",  #110 (line in Coconut source)
    "AbsoluteSize",  #111 (line in Coconut source)
    "absoluteSize",  #112 (line in Coconut source)
    "EmSize",  #113 (line in Coconut source)
    "ExSize",  #114 (line in Coconut source)
    "PercentageSize",  #115 (line in Coconut source)
    "percentageSize",  #116 (line in Coconut source)
    "PixelSize",  #117 (line in Coconut source)
    "Mixin"]  #118 (line in Coconut source)
