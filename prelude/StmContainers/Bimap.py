#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcf0aa3c3

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/StmContainers/Bimap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
StmContainers.Bimap (the stm-containers package): mutable one-to-one maps for
STM, which can be looked up in from both sides. A Bimap is two
StmContainers.Maps. This module is meant to be imported qualified.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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

import prelude.Focus as _F  #9 (line in Coconut source)
import prelude.StmContainers.Map as _Map  #10 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.classes import seqM  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #15 (line in Coconut source)
from prelude.DeferredFolds.UnfoldlM import UnfoldlM  #16 (line in Coconut source)
from prelude.Focus import Focus  #17 (line in Coconut source)
from prelude.ListT import ListT  #18 (line in Coconut source)


_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #21 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #21 (line in Coconut source)
class Bimap(_coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #21 (line in Coconut source)
    """
    data Bimap leftKey rightKey
    """  #24 (line in Coconut source)
    __slots__ = ("_rights", "_lefts")  #25 (line in Coconut source)

    def __init__(self, rights: _Map.Map[_coconut_typevar_L_0, _coconut_typevar_R_0], lefts: _Map.Map[_coconut_typevar_R_0, _coconut_typevar_L_0]) -> None:  #27 (line in Coconut source)
        self._rights = rights  # NOQA (initialization)  #28 (line in Coconut source)
        self._lefts = lefts  # NOQA (initialization)  #29 (line in Coconut source)


    def __repr__(self) -> str:  #31 (line in Coconut source)
        return "<Bimap>"  #31 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #31 (line in Coconut source)

_coconut_typevar_L_1 = _coconut.typing.TypeVar("_coconut_typevar_L_1", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #34 (line in Coconut source)

def _flipped(m: Bimap[_coconut_typevar_L_1, _coconut_typevar_R_1]) -> Bimap[_coconut_typevar_R_1, _coconut_typevar_L_1]:  #34 (line in Coconut source)
    return Bimap(m._lefts, m._rights)  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flipped)  #34 (line in Coconut source)


@do  #37 (line in Coconut source)
@_coconut_lazy_annotated  #38 (line in Coconut source)
async def new() -> STM[Bimap[T.Any, T.Any]]:  #38 (line in Coconut source)
    """
    new :: STM (Bimap leftKey rightKey)
    """  #41 (line in Coconut source)
    rights = await _Map.new()  #42 (line in Coconut source)
    lefts = await _Map.new()  #43 (line in Coconut source)
    return pure(Bimap(rights, lefts))  #44 (line in Coconut source)



@do  #47 (line in Coconut source)
@_coconut_lazy_annotated  #48 (line in Coconut source)
async def newIO() -> IO[Bimap[T.Any, T.Any]]:  #48 (line in Coconut source)
    """
    newIO :: IO (Bimap leftKey rightKey)
    """  #51 (line in Coconut source)
    rights = await _Map.newIO()  #52 (line in Coconut source)
    lefts = await _Map.newIO()  #53 (line in Coconut source)
    return pure(Bimap(rights, lefts))  #54 (line in Coconut source)



@_coconut_tco  #57 (line in Coconut source)
def null(m: Bimap[T.Any, T.Any]) -> STM[bool]:  #57 (line in Coconut source)
    """
    null :: Bimap leftKey rightKey -> STM Bool
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(_Map.null)(m._rights)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def size(m: Bimap[T.Any, T.Any]) -> STM[int]:  #64 (line in Coconut source)
    """
    size :: Bimap leftKey rightKey -> STM Int
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(_Map.size)(m._rights)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #64 (line in Coconut source)


if TYPE_CHECKING:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def _update_other(m: Bimap[T.Any, T.Any], left: T.Any, old: Maybe[T.Any], change: _F.Change[T.Any]) -> STM[T.Any]:  #71 (line in Coconut source)
        """Makes the change to a left key's right key in the map from right keys."""  #71 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, _F.Leave, '_F.Leave', 0)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _F.Remove, '_F.Remove', 0)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _F.Set, '_F.Set', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _F.Set, '_F.Set', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_F.Leave, _coconut.typing.cast(_F.Leave, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #79 (line in Coconut source)
        if _coconut.is_instance(change, _coconut_case_instance_0):  #79 (line in Coconut source)
            return pure(())  #79 (line in Coconut source)
        _coconut_case_item_0 = old  #80 (line in Coconut source)
        _coconut_case_item_1 = change  #80 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_F.Remove, _coconut.typing.cast(_F.Remove, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #80 (line in Coconut source)
        if _coconut.bool():  #80 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #80 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_1)  #80 (line in Coconut source)
            _coconut_case_right_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_0))[0]  #80 (line in Coconut source)
            return _Map.delete(_coconut_case_right_0, m._lefts)  #80 (line in Coconut source)
        _coconut_case_item_2 = old  #81 (line in Coconut source)
        _coconut_case_item_3 = change  #81 (line in Coconut source)
        if _coconut.bool():  #81 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Just)  #81 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _F.Set)  #81 (line in Coconut source)
            _coconut_case_left_0 = left  #81 (line in Coconut source)
            _coconut_case_right_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_2))[0]  #81 (line in Coconut source)
            new_right = _coconut.data_fields_tuple(_coconut.fields_of(_F.Set)(_coconut_case_item_3))[0]  #81 (line in Coconut source)
            if _coconut_case_right_1 != new_right:  #81 (line in Coconut source)
                return (seqM)(_Map.delete(_coconut_case_right_1, m._lefts), _take_over(m, _coconut_case_left_0, new_right))  #82 (line in Coconut source)
        if _coconut.isinstance(change, _F.Set):  #83 (line in Coconut source)
            _coconut_case_right_2 = _coconut.data_fields_tuple(_coconut.fields_of(_F.Set)(change))[0]  #83 (line in Coconut source)
            return _take_over(m, left, _coconut_case_right_2)  #83 (line in Coconut source)
        return pure(())  #84 (line in Coconut source)


else:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    @_coconut_match_params('4 m, left, old, change', {"m": 'Bimap[T.Any, T.Any]', "left": 'T.Any', "old": 'Maybe[T.Any]', "change": '_F.Change[T.Any]', "return": 'STM[T.Any]'})  #71 (line in Coconut source)
    def _update_other(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)
        """Makes the change to a left key's right key in the map from right keys."""  #71 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #71 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
        if not TYPE_CHECKING:  #71 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_sentinel  #71 (line in Coconut source)
        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if _coconut_match_args_len == 4:  #79 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[3]  #79 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_2, _F.Leave):  #79 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, _F.Leave, '_F.Leave', 0)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #79 (line in Coconut source)
                        _coconut_match_check_0 = None  #79 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, _F.Leave, '_F.Leave', 0, ())  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if not TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[2], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 4 else False  #80 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #80 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("m" not in _coconut_match_kwargs):  #80 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #80 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2]  #80 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[3]  #80 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))) and (_coconut_isinstance(_coconut_match_temp_5, _F.Remove)):  #80 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, _F.Remove, '_F.Remove', 0)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                        if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_6 is not None):  #80 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_match_temp_0[0]  #80 (line in Coconut source)
                            if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                _coconut_match_check_0 = True  #80 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #80 (line in Coconut source)
                            _coconut_match_check_0 = None  #80 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #80 (line in Coconut source)
                if _coconut_match_check_0:  #80 (line in Coconut source)
                    m = _coconut_match_set_name_m  #80 (line in Coconut source)
                    right = _coconut_match_set_name_right  #80 (line in Coconut source)

                    return _coconut_tail_call_of(_Map.delete)(right, m._lefts)  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #81 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("m" not in _coconut_match_kwargs) and ("left" not in _coconut_match_kwargs):  #81 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #81 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_args[1]  #81 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2]  #81 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[3]  #81 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))) and (_coconut_isinstance(_coconut_match_temp_8, _F.Set)):  #81 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_7 else _coconut_match_temp_7  # type: _coconut_matched_fields  #81 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_8, _F.Set, '_F.Set', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                        if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_1 is not None):  #81 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_match_temp_9[0]  #81 (line in Coconut source)
                            _coconut_match_set_name_new_right = _coconut_match_temp_1[0]  #81 (line in Coconut source)
                            if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                _coconut_match_check_0 = True  #81 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #81 (line in Coconut source)
                            _coconut_match_check_0 = None  #81 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_7, Just, 'Just', 1, ())  #81 (line in Coconut source)
                if _coconut_match_check_0:  #81 (line in Coconut source)
                    m = _coconut_match_set_name_m  #81 (line in Coconut source)
                    left = _coconut_match_set_name_left  #81 (line in Coconut source)
                    right = _coconut_match_set_name_right  #81 (line in Coconut source)
                    new_right = _coconut_match_set_name_new_right  #81 (line in Coconut source)
                    if right != new_right:  #81 (line in Coconut source)

                        return _coconut_tail_call_of((seqM))(_Map.delete(right, m._lefts), _take_over(m, left, new_right))  #82 (line in Coconut source)
                    else:  #81 (line in Coconut source)
                        _coconut_match_check_0 = False  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("m" not in _coconut_match_kwargs) and ("left" not in _coconut_match_kwargs):  #83 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[1]  #83 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[3]  #83 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_10 or _coconut_isinstance(_coconut_match_temp_10, _F.Set)):  #83 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, _F.Set, '_F.Set', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_10 else _coconut_match_temp_10  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_11[0]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #83 (line in Coconut source)
                        _coconut_match_check_0 = None  #83 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, _F.Set, '_F.Set', 1, ())  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                m = _coconut_match_set_name_m  #83 (line in Coconut source)
                left = _coconut_match_set_name_left  #83 (line in Coconut source)
                right = _coconut_match_set_name_right  #83 (line in Coconut source)

                return _coconut_tail_call_of(_take_over)(m, left, right)  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 4:  #84 (line in Coconut source)
                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                    _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #84 (line in Coconut source)



        if not _coconut_match_check_0:  #71 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _update_other', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #71 (line in Coconut source)




@do  #87 (line in Coconut source)
@_coconut_lazy_annotated  #88 (line in Coconut source)
async def _take_over(m: Bimap[T.Any, T.Any], left: T.Any, right: T.Any) -> STM[T.Any]:  #88 (line in Coconut source)
    """Makes left the only left key of a right one."""  #89 (line in Coconut source)
    before = await _Map.focus(_F.accessAndAdjust(ident, const(left)), right, m._lefts)  #90 (line in Coconut source)
    _coconut_case_match_to_0 = before  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_sentinel  #92 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #92 (line in Coconut source)
    if TYPE_CHECKING:  #92 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #92 (line in Coconut source)
        _coconut_match_set_name_other = _coconut.unmatched  #92 (line in Coconut source)
        other = _coconut.unmatched  #92 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #92 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #92 (line in Coconut source)
            _coconut_match_set_name_other = _coconut_match_temp_12[0]  #92 (line in Coconut source)
            _coconut_case_match_check_0 = True  #92 (line in Coconut source)
    if _coconut_case_match_check_0:  #92 (line in Coconut source)
        other = _coconut_match_set_name_other  #92 (line in Coconut source)
    if _coconut_case_match_check_0 and not (other != left):  #92 (line in Coconut source)
        _coconut_case_match_check_0 = False  #92 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #92 (line in Coconut source)
        if TYPE_CHECKING:  #92 (line in Coconut source)
            assert other != left  #92 (line in Coconut source)
        return _Map.delete(other, m._rights)  #93 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #94 (line in Coconut source)
        if TYPE_CHECKING:  #94 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #94 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_match_temp_12 is _coconut_case_match_to_0 or _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #94 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_12 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #94 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #94 (line in Coconut source)
                _coconut_case_match_check_0 = True  #94 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #94 (line in Coconut source)
            return pure(())  #95 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #96 (line in Coconut source)
        return _Map.insert(left, right, m._lefts)  #97 (line in Coconut source)



_coconut_typevar_L_2 = _coconut.typing.TypeVar("_coconut_typevar_L_2", infer_variance=True)  #101 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #101 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #101 (line in Coconut source)

@do  #100 (line in Coconut source)
@_coconut_lazy_annotated  #101 (line in Coconut source)
async def focusLeft(f: Focus[_coconut_typevar_R_2, _coconut_typevar_A_0], left: _coconut_typevar_L_2, m: Bimap[_coconut_typevar_L_2, _coconut_typevar_R_2]) -> STM[_coconut_typevar_A_0]:  #101 (line in Coconut source)
    """
    focusLeft :: (Hashable leftKey, Hashable rightKey) => Focus rightKey STM result -> leftKey -> Bimap leftKey rightKey -> STM result
    -- does something with the right key of a left one
    """  #105 (line in Coconut source)
    found = await _Map.focus(_F.extractingInput(_F.extractingChange(f)), left, m._rights)  #106 (line in Coconut source)
    (result, change), old = found  #107 (line in Coconut source)
    await _update_other(m, left, old, change)  #108 (line in Coconut source)
    return pure(result)  #109 (line in Coconut source)



_coconut_typevar_L_3 = _coconut.typing.TypeVar("_coconut_typevar_L_3", infer_variance=True)  #112 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #112 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def focusRight(f: Focus[_coconut_typevar_L_3, _coconut_typevar_A_1], right: _coconut_typevar_R_3, m: Bimap[_coconut_typevar_L_3, _coconut_typevar_R_3]) -> STM[_coconut_typevar_A_1]:  #112 (line in Coconut source)
    """
    focusRight :: (Hashable leftKey, Hashable rightKey) => Focus leftKey STM result -> rightKey -> Bimap leftKey rightKey -> STM result
    -- does something with the left key of a right one
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(focusLeft)(f, right, _flipped(m))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(focusRight)  #112 (line in Coconut source)


_coconut_typevar_L_4 = _coconut.typing.TypeVar("_coconut_typevar_L_4", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def lookupLeft(left: _coconut_typevar_L_4, m: Bimap[_coconut_typevar_L_4, _coconut_typevar_R_4]) -> STM[Maybe[_coconut_typevar_R_4]]:  #120 (line in Coconut source)
    """
    lookupLeft :: Hashable leftKey => leftKey -> Bimap leftKey rightKey -> STM (Maybe rightKey)
    -- the right key of a left one
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(_Map.lookup)(left, m._rights)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupLeft)  #120 (line in Coconut source)


_coconut_typevar_L_5 = _coconut.typing.TypeVar("_coconut_typevar_L_5", infer_variance=True)  #128 (line in Coconut source)
_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def lookupRight(right: _coconut_typevar_R_5, m: Bimap[_coconut_typevar_L_5, _coconut_typevar_R_5]) -> STM[Maybe[_coconut_typevar_L_5]]:  #128 (line in Coconut source)
    """
    lookupRight :: Hashable rightKey => rightKey -> Bimap leftKey rightKey -> STM (Maybe leftKey)
    -- the left key of a right one
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(_Map.lookup)(right, m._lefts)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupRight)  #128 (line in Coconut source)


_coconut_typevar_L_6 = _coconut.typing.TypeVar("_coconut_typevar_L_6", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def insertLeft(right: _coconut_typevar_R_6, left: _coconut_typevar_L_6, m: Bimap[_coconut_typevar_L_6, _coconut_typevar_R_6]) -> STM[Unit]:  #136 (line in Coconut source)
    """
    insertLeft :: (Hashable leftKey, Hashable rightKey) => rightKey -> leftKey -> Bimap leftKey rightKey -> STM ()
    -- in place of any pairs that either of them is in
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(focusLeft)(_F.insert(right), left, m)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertLeft)  #136 (line in Coconut source)


_coconut_typevar_L_7 = _coconut.typing.TypeVar("_coconut_typevar_L_7", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def insertRight(left: _coconut_typevar_L_7, right: _coconut_typevar_R_7, m: Bimap[_coconut_typevar_L_7, _coconut_typevar_R_7]) -> STM[Unit]:  #144 (line in Coconut source)
    """
    insertRight :: (Hashable leftKey, Hashable rightKey) => leftKey -> rightKey -> Bimap leftKey rightKey -> STM ()
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(focusRight)(_F.insert(left), right, m)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertRight)  #144 (line in Coconut source)


_coconut_typevar_L_8 = _coconut.typing.TypeVar("_coconut_typevar_L_8", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def deleteLeft(left: _coconut_typevar_L_8, m: Bimap[_coconut_typevar_L_8, T.Any]) -> STM[Unit]:  #151 (line in Coconut source)
    """
    deleteLeft :: (Hashable leftKey, Hashable rightKey) => leftKey -> Bimap leftKey rightKey -> STM ()
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(focusLeft)(_F.delete, left, m)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteLeft)  #151 (line in Coconut source)


_coconut_typevar_R_8 = _coconut.typing.TypeVar("_coconut_typevar_R_8", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def deleteRight(right: _coconut_typevar_R_8, m: Bimap[T.Any, _coconut_typevar_R_8]) -> STM[Unit]:  #158 (line in Coconut source)
    """
    deleteRight :: (Hashable leftKey, Hashable rightKey) => rightKey -> Bimap leftKey rightKey -> STM ()
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(focusRight)(_F.delete, right, m)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteRight)  #158 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def reset(m: Bimap[T.Any, T.Any]) -> STM[Unit]:  #165 (line in Coconut source)
    """
    reset :: Bimap leftKey rightKey -> STM ()
    -- removes everything
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_Map.reset(m._rights), _Map.reset(m._lefts))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reset)  #165 (line in Coconut source)


_coconut_typevar_L_9 = _coconut.typing.TypeVar("_coconut_typevar_L_9", infer_variance=True)  #173 (line in Coconut source)
_coconut_typevar_R_9 = _coconut.typing.TypeVar("_coconut_typevar_R_9", infer_variance=True)  #173 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def unfoldlM(m: Bimap[_coconut_typevar_L_9, _coconut_typevar_R_9]) -> UnfoldlM[STM, (_coconut.typing.Tuple[_coconut_typevar_L_9, _coconut_typevar_R_9])]:  #173 (line in Coconut source)
    """
    unfoldlM :: Bimap leftKey rightKey -> UnfoldlM STM (leftKey, rightKey)
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(_Map.unfoldlM)(m._rights)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldlM)  #173 (line in Coconut source)


_coconut_typevar_L_10 = _coconut.typing.TypeVar("_coconut_typevar_L_10", infer_variance=True)  #180 (line in Coconut source)
_coconut_typevar_R_10 = _coconut.typing.TypeVar("_coconut_typevar_R_10", infer_variance=True)  #180 (line in Coconut source)

@_coconut_tco  #183 (line in Coconut source)
def listT(m: Bimap[_coconut_typevar_L_10, _coconut_typevar_R_10]) -> ListT[STM, (_coconut.typing.Tuple[_coconut_typevar_L_10, _coconut_typevar_R_10])]:  #180 (line in Coconut source)
    """
    listT :: Bimap key value -> ListT STM (key, value)
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(_Map.listT)(m._rights)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listT)  #180 (line in Coconut source)


__all__ = [  #187 (line in Coconut source)
    "Bimap",  #188 (line in Coconut source)
    "null",  #189 (line in Coconut source)
    "size",  #190 (line in Coconut source)
    "focusRight",  #191 (line in Coconut source)
    "lookupLeft",  #192 (line in Coconut source)
    "lookupRight",  #193 (line in Coconut source)
    "insertLeft",  #194 (line in Coconut source)
    "insertRight",  #195 (line in Coconut source)
    "deleteLeft",  #196 (line in Coconut source)
    "deleteRight",  #197 (line in Coconut source)
    "reset",  #198 (line in Coconut source)
    "unfoldlM",  #199 (line in Coconut source)
    "listT",  #200 (line in Coconut source)
    "new",  #201 (line in Coconut source)
    "newIO",  #202 (line in Coconut source)
    "focusLeft"]  #203 (line in Coconut source)
