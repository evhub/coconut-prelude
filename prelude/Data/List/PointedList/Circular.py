#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4e40d40e

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Data/List/PointedList/Circular.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.List.PointedList.Circular: pointed lists whose end is followed by their
start, so that there's always a next element.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.Data.List.PointedList import PointedList  #7 (line in Coconut source)
from prelude.Data.List.PointedList import focus  #7 (line in Coconut source)
from prelude.Data.List.PointedList import singleton  #7 (line in Coconut source)
from prelude.Data.List.PointedList import fromList  #7 (line in Coconut source)
from prelude.Data.List.PointedList import fromListEnd  #7 (line in Coconut source)
from prelude.Data.List.PointedList import replace  #7 (line in Coconut source)
from prelude.Data.List.PointedList import insert  #7 (line in Coconut source)
from prelude.Data.List.PointedList import insertLeft  #7 (line in Coconut source)
from prelude.Data.List.PointedList import insertRight  #7 (line in Coconut source)
from prelude.Data.List.PointedList import deleteOthers  #7 (line in Coconut source)
from prelude.Data.List.PointedList import length  #7 (line in Coconut source)
from prelude.Data.List.PointedList import positions  #7 (line in Coconut source)
from prelude.Data.List.PointedList import contextMap  #7 (line in Coconut source)
from prelude.Data.List.PointedList import withFocus  #7 (line in Coconut source)
from prelude.Data.List.PointedList import find  #7 (line in Coconut source)
from prelude.Data.List.PointedList import index  #7 (line in Coconut source)
from prelude.Data.List.PointedList import _pointing  #7 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)

@_coconut_tco  #29 (line in Coconut source)
def next(xs: PointedList[_coconut_typevar_A_0]) -> PointedList[_coconut_typevar_A_0]:  #28 (line in Coconut source)
    """next :: PointedList a -> PointedList a"""  #29 (line in Coconut source)
    return _coconut_tail_call_of(moveN)(1, xs)  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(next)  #28 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #33 (line in Coconut source)

@_coconut_tco  #34 (line in Coconut source)
def previous(xs: PointedList[_coconut_typevar_A_1]) -> PointedList[_coconut_typevar_A_1]:  #33 (line in Coconut source)
    """previous :: PointedList a -> PointedList a"""  #34 (line in Coconut source)
    return _coconut_tail_call_of(moveN)(-1, xs)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(previous)  #33 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #38 (line in Coconut source)

@_coconut_tco  #39 (line in Coconut source)
def moveN(n: int, xs: PointedList[_coconut_typevar_A_2]) -> PointedList[_coconut_typevar_A_2]:  #38 (line in Coconut source)
    """moveN :: Int -> PointedList a -> PointedList a"""  #39 (line in Coconut source)
    return _coconut_tail_call_of(_pointing)(xs.__toList__(), (index(xs) + n) % length(xs))  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveN)  #38 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #43 (line in Coconut source)

@_coconut_tco  #44 (line in Coconut source)
def deleteLeft(xs: PointedList[_coconut_typevar_A_3]) -> Maybe[PointedList[_coconut_typevar_A_3]]:  #43 (line in Coconut source)
    """deleteLeft :: PointedList a -> Maybe (PointedList a) -- what's to the left is in focus"""  #44 (line in Coconut source)
    return _coconut_tail_call_of(_without)(xs, index(xs) - 1)  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteLeft)  #43 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #48 (line in Coconut source)

@_coconut_tco  #49 (line in Coconut source)
def deleteRight(xs: PointedList[_coconut_typevar_A_4]) -> Maybe[PointedList[_coconut_typevar_A_4]]:  #48 (line in Coconut source)
    """deleteRight :: PointedList a -> Maybe (PointedList a) -- what's to the right is in focus"""  #49 (line in Coconut source)
    return _coconut_tail_call_of(_without)(xs, index(xs))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteRight)  #48 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #53 (line in Coconut source)

@_coconut_tco  #54 (line in Coconut source)
def _without(xs: PointedList[_coconut_typevar_A_5], at: int) -> Maybe[PointedList[_coconut_typevar_A_5]]:  #53 (line in Coconut source)
    others = [*xs.reversedPrefix[::-1], *xs.suffix]  #54 (line in Coconut source)
    if others:  #55 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_pointing(others, at % len(others)))  #55 (line in Coconut source)
    return nothing  #55 (line in Coconut source)


#: delete :: PointedList a -> Maybe (PointedList a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #53 (line in Coconut source)


delete = deleteRight  #59 (line in Coconut source)


__all__ = [  #62 (line in Coconut source)
    "PointedList",  #63 (line in Coconut source)
    "focus",  #64 (line in Coconut source)
    "singleton",  #65 (line in Coconut source)
    "fromList",  #66 (line in Coconut source)
    "fromListEnd",  #67 (line in Coconut source)
    "replace",  #68 (line in Coconut source)
    "insert",  #69 (line in Coconut source)
    "insertLeft",  #70 (line in Coconut source)
    "insertRight",  #71 (line in Coconut source)
    "deleteOthers",  #72 (line in Coconut source)
    "length",  #73 (line in Coconut source)
    "positions",  #74 (line in Coconut source)
    "contextMap",  #75 (line in Coconut source)
    "withFocus",  #76 (line in Coconut source)
    "find",  #77 (line in Coconut source)
    "index",  #78 (line in Coconut source)
    "next",  #79 (line in Coconut source)
    "previous",  #80 (line in Coconut source)
    "delete",  #81 (line in Coconut source)
    "deleteLeft",  #82 (line in Coconut source)
    "deleteRight",  #83 (line in Coconut source)
    "moveN"]  #84 (line in Coconut source)
