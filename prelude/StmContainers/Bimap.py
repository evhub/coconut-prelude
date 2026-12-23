#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa51cbfb2

# Compiled with Coconut version 3.4.0-post_dev36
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
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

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
async def new() -> STM[Bimap[T.Any, T.Any]]:  #38 (line in Coconut source)
    """
    new :: STM (Bimap leftKey rightKey)
    """  #41 (line in Coconut source)
    rights = await _Map.new()  #42 (line in Coconut source)
    lefts = await _Map.new()  #43 (line in Coconut source)
    return pure(Bimap(rights, lefts))  #44 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(new)  #37 (line in Coconut source)


@do  #47 (line in Coconut source)
async def newIO() -> IO[Bimap[T.Any, T.Any]]:  #48 (line in Coconut source)
    """
    newIO :: IO (Bimap leftKey rightKey)
    """  #51 (line in Coconut source)
    rights = await _Map.newIO()  #52 (line in Coconut source)
    lefts = await _Map.newIO()  #53 (line in Coconut source)
    return pure(Bimap(rights, lefts))  #54 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(newIO)  #47 (line in Coconut source)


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

        _coconut_case_fields_0 = _coconut_match_fields(None, _F.Leave, '_F.Leave', 0)  # type: _coconut_matched_fields  #74 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _F.Remove, '_F.Remove', 0)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _F.Set, '_F.Set', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _F.Set, '_F.Set', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_F.Leave, _coconut.typing.cast(_F.Leave, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #74 (line in Coconut source)
        if _coconut.is_instance(change, _coconut_case_instance_0):  #74 (line in Coconut source)
            return pure(())  #74 (line in Coconut source)
        _coconut_case_item_0 = old  #75 (line in Coconut source)
        _coconut_case_item_1 = change  #75 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_F.Remove, _coconut.typing.cast(_F.Remove, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #75 (line in Coconut source)
        if _coconut.bool():  #75 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #75 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_1)  #75 (line in Coconut source)
            _coconut_case_right_0 = _coconut.fields_of(Just)(_coconut_case_item_0)[0]  #75 (line in Coconut source)
            return _Map.delete(_coconut_case_right_0, m._lefts)  #75 (line in Coconut source)
        _coconut_case_item_2 = old  #76 (line in Coconut source)
        _coconut_case_item_3 = change  #76 (line in Coconut source)
        if _coconut.bool():  #76 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Just)  #76 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _F.Set)  #76 (line in Coconut source)
            _coconut_case_left_0 = left  #76 (line in Coconut source)
            _coconut_case_right_1 = _coconut.fields_of(Just)(_coconut_case_item_2)[0]  #76 (line in Coconut source)
            new_right = _coconut.fields_of(_F.Set)(_coconut_case_item_3)[0]  #76 (line in Coconut source)
            if _coconut_case_right_1 != new_right:  #76 (line in Coconut source)
                return (seqM)(_Map.delete(_coconut_case_right_1, m._lefts), _take_over(m, _coconut_case_left_0, new_right))  #77 (line in Coconut source)
        if _coconut.isinstance(change, _F.Set):  #78 (line in Coconut source)
            _coconut_case_right_2 = _coconut.fields_of(_F.Set)(change)[0]  #78 (line in Coconut source)
            return _take_over(m, left, _coconut_case_right_2)  #78 (line in Coconut source)
        return pure(())  #79 (line in Coconut source)


else:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    @_coconut_match_params('4 m, left, old, change', {"m": 'Bimap[T.Any, T.Any]', "left": 'T.Any', "old": 'Maybe[T.Any]', "change": '_F.Change[T.Any]', "return": 'STM[T.Any]'})  #72 (line in Coconut source)
    def _update_other(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)
        """Makes the change to a left key's right key in the map from right keys."""  #71 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #71 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
        if not _coconut_match_check_0:  #74 (line in Coconut source)
            if _coconut_match_args_len == 4:  #74 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[3]  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _F.Leave):  #74 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, _F.Leave, '_F.Leave', 0)  # type: _coconut_matched_fields  #74 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("m" not in _coconut_match_kwargs):  #75 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #75 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #75 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[3]  #75 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_2, Just)) and (_coconut.isinstance(_coconut_match_temp_3, _F.Remove)):  #75 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, _F.Remove, '_F.Remove', 0)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    if (_coconut_match_temp_4 is not None) and (_coconut_match_temp_5 is not None):  #75 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_4[0]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                m = _coconut_match_set_name_m  #75 (line in Coconut source)
                right = _coconut_match_set_name_right  #75 (line in Coconut source)

                return _coconut_tail_call_of(_Map.delete)(right, m._lefts)  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("m" not in _coconut_match_kwargs) and ("left" not in _coconut_match_kwargs):  #76 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #76 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[1]  #76 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #76 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[3]  #76 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_6, Just)) and (_coconut.isinstance(_coconut_match_temp_7, _F.Set)):  #76 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, _F.Set, '_F.Set', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_9 is not None):  #76 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_8[0]  #76 (line in Coconut source)
                        _coconut_match_set_name_new_right = _coconut_match_temp_9[0]  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                m = _coconut_match_set_name_m  #76 (line in Coconut source)
                left = _coconut_match_set_name_left  #76 (line in Coconut source)
                right = _coconut_match_set_name_right  #76 (line in Coconut source)
                new_right = _coconut_match_set_name_new_right  #76 (line in Coconut source)
                if right != new_right:  #76 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(_Map.delete(right, m._lefts), _take_over(m, left, new_right))  #77 (line in Coconut source)
                else:  #76 (line in Coconut source)
                    _coconut_match_check_0 = False  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("m" not in _coconut_match_kwargs) and ("left" not in _coconut_match_kwargs):  #78 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #78 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[1]  #78 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[3]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _F.Set):  #78 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, _F.Set, '_F.Set', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #78 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_11[0]  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                m = _coconut_match_set_name_m  #78 (line in Coconut source)
                left = _coconut_match_set_name_left  #78 (line in Coconut source)
                right = _coconut_match_set_name_right  #78 (line in Coconut source)

                return _coconut_tail_call_of(_take_over)(m, left, right)  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if _coconut_match_args_len == 4:  #79 (line in Coconut source)
                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                    _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #79 (line in Coconut source)



        if _coconut_match_check_0 is False:  #71 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _update_other:', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)




@do  #82 (line in Coconut source)
async def _take_over(m: Bimap[T.Any, T.Any], left: T.Any, right: T.Any) -> STM[T.Any]:  #83 (line in Coconut source)
    """Makes left the only left key of a right one."""  #84 (line in Coconut source)
    before = await _Map.focus(_F.accessAndAdjust(ident, const(left)), right, m._lefts)  #85 (line in Coconut source)
    _coconut_case_match_to_0 = before  #86 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #87 (line in Coconut source)
    if TYPE_CHECKING:  #87 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #87 (line in Coconut source)
        _coconut_match_set_name_other = _coconut_sentinel  #87 (line in Coconut source)
        other = _coconut_sentinel  #87 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #87 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #87 (line in Coconut source)
            _coconut_match_set_name_other = _coconut_match_temp_12[0]  #87 (line in Coconut source)
            _coconut_case_match_check_0 = True  #87 (line in Coconut source)
    if _coconut_case_match_check_0:  #87 (line in Coconut source)
        other = _coconut_match_set_name_other  #87 (line in Coconut source)
    if _coconut_case_match_check_0 and not (other != left):  #87 (line in Coconut source)
        _coconut_case_match_check_0 = False  #87 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #87 (line in Coconut source)
        if TYPE_CHECKING:  #87 (line in Coconut source)
            assert other != left  #87 (line in Coconut source)
        return _Map.delete(other, m._rights)  #88 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #89 (line in Coconut source)
        if TYPE_CHECKING:  #89 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #89 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #89 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #89 (line in Coconut source)
                _coconut_case_match_check_0 = True  #89 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #89 (line in Coconut source)
            return pure(())  #90 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #91 (line in Coconut source)
        return _Map.insert(left, right, m._lefts)  #92 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_over)  #82 (line in Coconut source)


_coconut_typevar_L_2 = _coconut.typing.TypeVar("_coconut_typevar_L_2", infer_variance=True)  #95 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #95 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #95 (line in Coconut source)

@do  #95 (line in Coconut source)
async def focusLeft(f: Focus[_coconut_typevar_R_2, _coconut_typevar_A_0], left: _coconut_typevar_L_2, m: Bimap[_coconut_typevar_L_2, _coconut_typevar_R_2]) -> STM[_coconut_typevar_A_0]:  #96 (line in Coconut source)
    """
    focusLeft :: (Hashable leftKey, Hashable rightKey) => Focus rightKey STM result -> leftKey -> Bimap leftKey rightKey -> STM result
    -- does something with the right key of a left one
    """  #100 (line in Coconut source)
    found = await _Map.focus(_F.extractingInput(_F.extractingChange(f)), left, m._rights)  #101 (line in Coconut source)
    (result, change), old = found  #102 (line in Coconut source)
    await _update_other(m, left, old, change)  #103 (line in Coconut source)
    return pure(result)  #104 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(focusLeft)  #95 (line in Coconut source)


_coconut_typevar_L_3 = _coconut.typing.TypeVar("_coconut_typevar_L_3", infer_variance=True)  #107 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #107 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def focusRight(f: Focus[_coconut_typevar_L_3, _coconut_typevar_A_1], right: _coconut_typevar_R_3, m: Bimap[_coconut_typevar_L_3, _coconut_typevar_R_3]) -> STM[_coconut_typevar_A_1]:  #107 (line in Coconut source)
    """
    focusRight :: (Hashable leftKey, Hashable rightKey) => Focus leftKey STM result -> rightKey -> Bimap leftKey rightKey -> STM result
    -- does something with the left key of a right one
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(focusLeft)(f, right, _flipped(m))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(focusRight)  #107 (line in Coconut source)


_coconut_typevar_L_4 = _coconut.typing.TypeVar("_coconut_typevar_L_4", infer_variance=True)  #115 (line in Coconut source)
_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def lookupLeft(left: _coconut_typevar_L_4, m: Bimap[_coconut_typevar_L_4, _coconut_typevar_R_4]) -> STM[Maybe[_coconut_typevar_R_4]]:  #115 (line in Coconut source)
    """
    lookupLeft :: Hashable leftKey => leftKey -> Bimap leftKey rightKey -> STM (Maybe rightKey)
    -- the right key of a left one
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(_Map.lookup)(left, m._rights)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupLeft)  #115 (line in Coconut source)


_coconut_typevar_L_5 = _coconut.typing.TypeVar("_coconut_typevar_L_5", infer_variance=True)  #123 (line in Coconut source)
_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def lookupRight(right: _coconut_typevar_R_5, m: Bimap[_coconut_typevar_L_5, _coconut_typevar_R_5]) -> STM[Maybe[_coconut_typevar_L_5]]:  #123 (line in Coconut source)
    """
    lookupRight :: Hashable rightKey => rightKey -> Bimap leftKey rightKey -> STM (Maybe leftKey)
    -- the left key of a right one
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(_Map.lookup)(right, m._lefts)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupRight)  #123 (line in Coconut source)


_coconut_typevar_L_6 = _coconut.typing.TypeVar("_coconut_typevar_L_6", infer_variance=True)  #131 (line in Coconut source)
_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #131 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def insertLeft(right: _coconut_typevar_R_6, left: _coconut_typevar_L_6, m: Bimap[_coconut_typevar_L_6, _coconut_typevar_R_6]) -> STM[Unit]:  #131 (line in Coconut source)
    """
    insertLeft :: (Hashable leftKey, Hashable rightKey) => rightKey -> leftKey -> Bimap leftKey rightKey -> STM ()
    -- in place of any pairs that either of them is in
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(focusLeft)(_F.insert(right), left, m)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertLeft)  #131 (line in Coconut source)


_coconut_typevar_L_7 = _coconut.typing.TypeVar("_coconut_typevar_L_7", infer_variance=True)  #139 (line in Coconut source)
_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def insertRight(left: _coconut_typevar_L_7, right: _coconut_typevar_R_7, m: Bimap[_coconut_typevar_L_7, _coconut_typevar_R_7]) -> STM[Unit]:  #139 (line in Coconut source)
    """
    insertRight :: (Hashable leftKey, Hashable rightKey) => leftKey -> rightKey -> Bimap leftKey rightKey -> STM ()
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(focusRight)(_F.insert(left), right, m)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertRight)  #139 (line in Coconut source)


_coconut_typevar_L_8 = _coconut.typing.TypeVar("_coconut_typevar_L_8", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def deleteLeft(left: _coconut_typevar_L_8, m: Bimap[_coconut_typevar_L_8, T.Any]) -> STM[Unit]:  #146 (line in Coconut source)
    """
    deleteLeft :: (Hashable leftKey, Hashable rightKey) => leftKey -> Bimap leftKey rightKey -> STM ()
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(focusLeft)(_F.delete, left, m)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteLeft)  #146 (line in Coconut source)


_coconut_typevar_R_8 = _coconut.typing.TypeVar("_coconut_typevar_R_8", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def deleteRight(right: _coconut_typevar_R_8, m: Bimap[T.Any, _coconut_typevar_R_8]) -> STM[Unit]:  #153 (line in Coconut source)
    """
    deleteRight :: (Hashable leftKey, Hashable rightKey) => rightKey -> Bimap leftKey rightKey -> STM ()
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(focusRight)(_F.delete, right, m)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteRight)  #153 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def reset(m: Bimap[T.Any, T.Any]) -> STM[Unit]:  #160 (line in Coconut source)
    """
    reset :: Bimap leftKey rightKey -> STM ()
    -- removes everything
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_Map.reset(m._rights), _Map.reset(m._lefts))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reset)  #160 (line in Coconut source)


_coconut_typevar_L_9 = _coconut.typing.TypeVar("_coconut_typevar_L_9", infer_variance=True)  #168 (line in Coconut source)
_coconut_typevar_R_9 = _coconut.typing.TypeVar("_coconut_typevar_R_9", infer_variance=True)  #168 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def unfoldlM(m: Bimap[_coconut_typevar_L_9, _coconut_typevar_R_9]) -> UnfoldlM[STM, (_coconut.typing.Tuple[_coconut_typevar_L_9, _coconut_typevar_R_9])]:  #168 (line in Coconut source)
    """
    unfoldlM :: Bimap leftKey rightKey -> UnfoldlM STM (leftKey, rightKey)
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(_Map.unfoldlM)(m._rights)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldlM)  #168 (line in Coconut source)


_coconut_typevar_L_10 = _coconut.typing.TypeVar("_coconut_typevar_L_10", infer_variance=True)  #175 (line in Coconut source)
_coconut_typevar_R_10 = _coconut.typing.TypeVar("_coconut_typevar_R_10", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def listT(m: Bimap[_coconut_typevar_L_10, _coconut_typevar_R_10]) -> ListT[STM, (_coconut.typing.Tuple[_coconut_typevar_L_10, _coconut_typevar_R_10])]:  #175 (line in Coconut source)
    """
    listT :: Bimap key value -> ListT STM (key, value)
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(_Map.listT)(m._rights)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listT)  #175 (line in Coconut source)


__all__ = [  #182 (line in Coconut source)
    "Bimap",  #183 (line in Coconut source)
    "null",  #184 (line in Coconut source)
    "size",  #185 (line in Coconut source)
    "focusRight",  #186 (line in Coconut source)
    "lookupLeft",  #187 (line in Coconut source)
    "lookupRight",  #188 (line in Coconut source)
    "insertLeft",  #189 (line in Coconut source)
    "insertRight",  #190 (line in Coconut source)
    "deleteLeft",  #191 (line in Coconut source)
    "deleteRight",  #192 (line in Coconut source)
    "reset",  #193 (line in Coconut source)
    "unfoldlM",  #194 (line in Coconut source)
    "listT"]  #195 (line in Coconut source)
