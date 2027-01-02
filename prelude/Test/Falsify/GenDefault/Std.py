#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb4b3e099

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Test/Falsify/GenDefault/Std.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Falsify.GenDefault.Std: falsify's own choice of a generator for each type.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
import collections.abc as _abc  #6 (line in Coconut source)

from prelude.Data.Int import Int  #8 (line in Coconut source)
from prelude.Data.Int import Int8  #8 (line in Coconut source)
from prelude.Data.Int import Int16  #8 (line in Coconut source)
from prelude.Data.Int import Int32  #8 (line in Coconut source)
from prelude.Data.Int import Int64  #8 (line in Coconut source)
from prelude.Data.Word import Word  #9 (line in Coconut source)
from prelude.Data.Word import Word8  #9 (line in Coconut source)
from prelude.Data.Word import Word16  #9 (line in Coconut source)
from prelude.Data.Word import Word32  #9 (line in Coconut source)
from prelude.Data.Word import Word64  #9 (line in Coconut source)
from prelude.Test.Falsify.GenDefault import Char  #10 (line in Coconut source)
from prelude.Test.Falsify.GenDefault import GenDefault  #10 (line in Coconut source)
from prelude.Test.Falsify.GenDefault import _tuple_of  #10 (line in Coconut source)
from prelude.Test.Falsify.GenDefault import genDefault  #10 (line in Coconut source)
from prelude.Test.Falsify.GenDefault import viaEnum  #10 (line in Coconut source)
from prelude.Test.Falsify.GenDefault import viaIntegral  #10 (line in Coconut source)
from prelude.Test.Falsify.GenDefault import viaList  #10 (line in Coconut source)
from prelude.Test.Falsify.GenDefault import viaString  #10 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import Gen  #13 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import _Pure  #13 (line in Coconut source)


@_coconut_tco  #16 (line in Coconut source)
def _list(make: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any], tag: GenDefault, a: T.Any=int) -> Gen[T.Any]:  #16 (line in Coconut source)
    return _coconut_tail_call_of(viaList)(tag, make, a, 0, 10)  #17 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list)  #16 (line in Coconut source)


@_coconut_tco  #20 (line in Coconut source)
def _tuple(tag: GenDefault, *args: T.Any) -> Gen[T.Any]:  #20 (line in Coconut source)
    if len(args) == 2 and args[1] is ...:  #21 (line in Coconut source)
        return _coconut_tail_call_of(viaList)(tag, tuple, args[0], 0, 10)  #21 (line in Coconut source)
    return _coconut_tail_call_of(_tuple_of)([genDefault(tag, a) for a in args])  #22 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tuple)  #20 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def _dict(tag: GenDefault, k: T.Any=int, v: T.Any=int) -> Gen[T.Any]:  #26 (line in Coconut source)
    return _coconut_tail_call_of(viaList)(tag, dict, tuple[k, v], 0, 10)  #27 (line in Coconut source)


#: data Std
#: -- any number, which for an int is one that fits into Haskell's Int, and any
#: --  character; besides the types that Haskell has, also strs, lists, dicts,
#: --  and frozensets of up to 10 elements
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dict)  #26 (line in Coconut source)


Std = GenDefault(frozendict({  #34 (line in Coconut source)
    int: lambda _: viaIntegral(Int).__fmap__(int),  #35 (line in Coconut source)
    bool: lambda _: viaEnum(bool),  #36 (line in Coconut source)
    Char: lambda _: viaEnum(str),  #37 (line in Coconut source)
    type(None): lambda _: _Pure(None),  #38 (line in Coconut source)
    str: lambda tag: viaString(tag, str, 0, 10),  #39 (line in Coconut source)
    tuple: _tuple,  #40 (line in Coconut source)
    dict: _dict,  #41 (line in Coconut source)
    _abc.Mapping: _dict,  #42 (line in Coconut source)
    **{tp: _coconut_partial(_list, make) for tp, make in (  #43 (line in Coconut source)
        (list, list),  #44 (line in Coconut source)
        (_abc.Sequence, list),  #45 (line in Coconut source)
        (_abc.Iterable, list),  #46 (line in Coconut source)
        (frozenset, frozenset),  #47 (line in Coconut source)
        (_abc.Set, frozenset))},  #48 (line in Coconut source)
    **{tp: const(viaIntegral(tp)) for tp in (  #50 (line in Coconut source)
        Int, Int8, Int16, Int32, Int64, Word, Word8, Word16, Word32, Word64)}}))  #51 (line in Coconut source)


__all__ = ["Std",]  #56 (line in Coconut source)
