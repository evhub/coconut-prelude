#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x39981c5c

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/Text/TypeScript.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.TypeScript (the shakespeare package): TypeScript templates, which the tsc
command turns into JavaScript (by way of sh, as in Haskell). They're like
Text.Julius's.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Text.Julius import javascriptSettings  #10 (line in Coconut source)
from prelude.Text.Julius import JavascriptUrl  #10 (line in Coconut source)
from prelude.Text.Shakespeare import PreConvert  #11 (line in Coconut source)
from prelude.Text.Shakespeare import ReadProcess  #11 (line in Coconut source)
from prelude.Text.Shakespeare import shakespeareFile  #11 (line in Coconut source)
from prelude.Text.Shakespeare import shakespeareFileReload  #11 (line in Coconut source)
from prelude.Text.Shakespeare import shakespeareFromString  #11 (line in Coconut source)
from prelude.Text.Shakespeare import WrapInsertion  #11 (line in Coconut source)
from prelude.Text.Shakespeare.Base import Scope  #19 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def _compiled(extension: str, options: str) -> ReadProcess:  #22 (line in Coconut source)
    return _coconut_tail_call_of(ReadProcess)(  #22 (line in Coconut source)
        "sh", [  #23 (line in Coconut source)
            "-c",  #25 (line in Coconut source)
            f"TMP_IN=$(mktemp XXXXXXXXXX.{extension}); TMP_OUT=$(mktemp XXXXXXXXXX.js); "  #26 (line in Coconut source)
            + "cat /dev/stdin > ${TMP_IN} && tsc "  #27 (line in Coconut source)
            + options  #28 (line in Coconut source)
            + "--out ${TMP_OUT} ${TMP_IN} && cat ${TMP_OUT}; rm ${TMP_IN} && rm ${TMP_OUT}"])  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compiled)  #22 (line in Coconut source)


_wrapping = WrapInsertion(  #34 (line in Coconut source)
    wrapInsertionIndent=nothing,  #35 (line in Coconut source)
    wrapInsertionStartBegin=";(function(",  #36 (line in Coconut source)
    wrapInsertionSeparator=", ",  #37 (line in Coconut source)
    wrapInsertionStartClose="){",  #38 (line in Coconut source)
    wrapInsertionEnd="})",  #39 (line in Coconut source)
    wrapInsertionAddParens=False)  #40 (line in Coconut source)

#: typeScriptSettings :: ShakespeareSettings
typeScriptSettings = javascriptSettings._replace(  #44 (line in Coconut source)
    preConversion=Just(PreConvert(_compiled("ts", ""), "'\"", "//", Just(_wrapping))))  #45 (line in Coconut source)

#: typeScriptJSXSettings :: ShakespeareSettings
typeScriptJSXSettings = javascriptSettings._replace(  #49 (line in Coconut source)
    preConversion=Just(  #50 (line in Coconut source)
        PreConvert(  #51 (line in Coconut source)
            _compiled("tsx", "--module amd --jsx react "), "'\"", "//", Just(_wrapping))))  #52 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def tsc(s: str, /, *scopes: Scope, **names: T.Any) -> JavascriptUrl[T.Any]:  #58 (line in Coconut source)
    """
    tsc :: QuasiQuoter
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(shakespeareFromString)(typeScriptSettings, s, *scopes, **names)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsc)  #58 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def typeScriptFile(  #65 (line in Coconut source)
    path: str, /,  #66 (line in Coconut source)
    *scopes: Scope,  #68 (line in Coconut source)
    **names: T.Any  #69 (line in Coconut source)
    ) -> JavascriptUrl[T.Any]:  #70 (line in Coconut source)
    """
    typeScriptFile :: FilePath -> Q Exp
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(shakespeareFile)(typeScriptSettings, path, *scopes, **names)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeScriptFile)  #65 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def typeScriptFileReload(  #77 (line in Coconut source)
    path: str, /,  #78 (line in Coconut source)
    *scopes: Scope,  #80 (line in Coconut source)
    **names: T.Any  #81 (line in Coconut source)
    ) -> JavascriptUrl[T.Any]:  #82 (line in Coconut source)
    """
    typeScriptFileReload :: FilePath -> Q Exp
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(shakespeareFileReload)(typeScriptSettings, path, *scopes, **names)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeScriptFileReload)  #77 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def tscJSX(s: str, /, *scopes: Scope, **names: T.Any) -> JavascriptUrl[T.Any]:  #89 (line in Coconut source)
    """
    tscJSX :: QuasiQuoter
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(shakespeareFromString)(typeScriptJSXSettings, s, *scopes, **names)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tscJSX)  #89 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def typeScriptJSXFile(  #96 (line in Coconut source)
    path: str, /,  #97 (line in Coconut source)
    *scopes: Scope,  #99 (line in Coconut source)
    **names: T.Any  #100 (line in Coconut source)
    ) -> JavascriptUrl[T.Any]:  #101 (line in Coconut source)
    """
    typeScriptJSXFile :: FilePath -> Q Exp
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(shakespeareFile)(typeScriptJSXSettings, path, *scopes, **names)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeScriptJSXFile)  #96 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def typeScriptJSXFileReload(  #108 (line in Coconut source)
    path: str, /,  #109 (line in Coconut source)
    *scopes: Scope,  #111 (line in Coconut source)
    **names: T.Any  #112 (line in Coconut source)
    ) -> JavascriptUrl[T.Any]:  #113 (line in Coconut source)
    """
    typeScriptJSXFileReload :: FilePath -> Q Exp
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(shakespeareFileReload)(typeScriptJSXSettings, path, *scopes, **names)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeScriptJSXFileReload)  #108 (line in Coconut source)


__all__ = [  #120 (line in Coconut source)
    "tsc",  #121 (line in Coconut source)
    "typeScriptFile",  #122 (line in Coconut source)
    "typeScriptFileReload",  #123 (line in Coconut source)
    "typeScriptSettings",  #124 (line in Coconut source)
    "tscJSX",  #125 (line in Coconut source)
    "typeScriptJSXFile",  #126 (line in Coconut source)
    "typeScriptJSXFileReload",  #127 (line in Coconut source)
    "typeScriptJSXSettings"]  #128 (line in Coconut source)
