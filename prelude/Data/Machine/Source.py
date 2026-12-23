#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb261f1d8

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Data/Machine/Source.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Machine.Source: machines that never ask for an input.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.enum import enumFromTo  #7 (line in Coconut source)
from prelude.base.foldable import toList  #8 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
from prelude.Data.Machine.Is import Is  #10 (line in Coconut source)
from prelude.Data.Machine.Process import _giving  #11 (line in Coconut source)
from prelude.Data.Machine.Process import feedTo  #11 (line in Coconut source)
from prelude.Data.Machine.Process import taking  #11 (line in Coconut source)
from prelude.Data.Machine.Type import Acting  #12 (line in Coconut source)
from prelude.Data.Machine.Type import Await  #12 (line in Coconut source)
from prelude.Data.Machine.Type import Later  #12 (line in Coconut source)
from prelude.Data.Machine.Type import MachineT  #12 (line in Coconut source)
from prelude.Data.Machine.Type import Yield  #12 (line in Coconut source)
from prelude.Data.Machine.Type import acting  #12 (line in Coconut source)
from prelude.Data.Machine.Type import stopped  #12 (line in Coconut source)

#: type Source b = forall k. Machine k b
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #15 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    Source = _coconut.TypeAliasType("Source", 'MachineT[T.Any, _coconut_typevar_B_0]', type_params=(_coconut_typevar_B_0,))  # type: _coconut.typing.TypeAlias  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    Source = _coconut_type_alias('Source', 'MachineT[T.Any, _coconut_typevar_B_0]', _coconut.globals(), None, None, (_coconut_typevar_B_0,))  #15 (line in Coconut source)

#: type SourceT m b = forall k. MachineT m k b
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #17 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    SourceT = _coconut.TypeAliasType("SourceT", 'MachineT[T.Any, _coconut_typevar_B_1]', type_params=(_coconut_typevar_B_1,))  # type: _coconut.typing.TypeAlias  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    SourceT = _coconut_type_alias('SourceT', 'MachineT[T.Any, _coconut_typevar_B_1]', _coconut.globals(), None, None, (_coconut_typevar_B_1,))  #17 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #20 (line in Coconut source)

@_coconut_tco  #20 (line in Coconut source)
def source(xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> MachineT[T.Any, _coconut_typevar_A_0]:  #20 (line in Coconut source)
    """
    source :: Foldable f => f b -> Source b
    -- gives everything in a container, or in any iterable, which can be infinite
    """  #24 (line in Coconut source)
    return _coconut_tail_call_of(_giving)(toList(xs), stopped)  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(source)  #20 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #28 (line in Coconut source)

@_coconut_tco  #28 (line in Coconut source)
def repeated(x: _coconut_typevar_A_1) -> MachineT[T.Any, _coconut_typevar_A_1]:  #28 (line in Coconut source)
    """
    repeated :: o -> Source o
    -- gives x again and again
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(Yield)(x, Later(lambda: repeated(x)))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeated)  #28 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #36 (line in Coconut source)

@_coconut_tco  #36 (line in Coconut source)
def cycled(xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> MachineT[T.Any, _coconut_typevar_A_2]:  #36 (line in Coconut source)
    """
    cycled :: Foldable f => f b -> Source b
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(source)(cycle(list(toList(xs))))  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycled)  #36 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #43 (line in Coconut source)

@_coconut_tco  #43 (line in Coconut source)
def cap(p: MachineT[Is[_coconut_typevar_A_3], _coconut_typevar_B_2], s: MachineT[T.Any, _coconut_typevar_A_3]) -> MachineT[T.Any, _coconut_typevar_B_2]:  #43 (line in Coconut source)
    """
    cap :: Process a b -> Source a -> Source b
    -- a source from a process and what to give it
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(feedTo)(s, p)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cap)  #43 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def plug(m: MachineT[T.Any, T.Any]) -> MachineT[T.Any, T.Any]:  #51 (line in Coconut source)
    """
    plug :: Monad m => MachineT m k o -> SourceT m o
    -- a machine that doesn't get any input
    """  #55 (line in Coconut source)
    _coconut_case_match_to_0 = m  #56 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #57 (line in Coconut source)
    if TYPE_CHECKING:  #57 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #57 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #57 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #57 (line in Coconut source)
        x = _coconut_sentinel  #57 (line in Coconut source)
        rest = _coconut_sentinel  #57 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Yield):  #57 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #57 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #57 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #57 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #57 (line in Coconut source)
            _coconut_case_match_check_0 = True  #57 (line in Coconut source)
    if _coconut_case_match_check_0:  #57 (line in Coconut source)
        x = _coconut_match_set_name_x  #57 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #57 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #57 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(x, Later(lambda: plug(rest)))  #58 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #59 (line in Coconut source)
        if TYPE_CHECKING:  #59 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #59 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut_sentinel  #59 (line in Coconut source)
            otherwise = _coconut_sentinel  #59 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Await):  #59 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Await, 'Await', 3)  # type: _coconut_matched_fields  #59 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #59 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_1[2]  #59 (line in Coconut source)
                _coconut_case_match_check_0 = True  #59 (line in Coconut source)
        if _coconut_case_match_check_0:  #59 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #59 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #59 (line in Coconut source)
            return _coconut_tail_call_of(plug)(otherwise)  #60 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #61 (line in Coconut source)
        if TYPE_CHECKING:  #61 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #61 (line in Coconut source)
            _coconut_match_set_name_get = _coconut_sentinel  #61 (line in Coconut source)
            get = _coconut_sentinel  #61 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Later):  #61 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Later, 'Later', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #61 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_match_temp_2[0]  #61 (line in Coconut source)
                _coconut_case_match_check_0 = True  #61 (line in Coconut source)
        if _coconut_case_match_check_0:  #61 (line in Coconut source)
            get = _coconut_match_set_name_get  #61 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #61 (line in Coconut source)
            return _coconut_tail_call_of(Later)(lambda: plug(get()))  #62 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #63 (line in Coconut source)
        if TYPE_CHECKING:  #63 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #63 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #63 (line in Coconut source)
            action = _coconut_sentinel  #63 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Acting):  #63 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #63 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #63 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_3[0]  #63 (line in Coconut source)
                _coconut_case_match_check_0 = True  #63 (line in Coconut source)
        if _coconut_case_match_check_0:  #63 (line in Coconut source)
            action = _coconut_match_set_name_action  #63 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #63 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, plug)  #64 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #65 (line in Coconut source)
        return stopped  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plug)  #51 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def iterated(func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_A_4], x: _coconut_typevar_A_4) -> MachineT[T.Any, _coconut_typevar_A_4]:  #69 (line in Coconut source)
    """
    iterated :: (a -> a) -> a -> Source a
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(Yield)(x, Later(lambda: iterated(func, func(x))))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterated)  #69 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #76 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def replicated(n: int, x: _coconut_typevar_A_5) -> MachineT[T.Any, _coconut_typevar_A_5]:  #76 (line in Coconut source)
    """
    replicated :: Int -> a -> Source a
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(feedTo)(repeated(x), taking(n))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicated)  #76 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def enumerateFromTo(start: _coconut_typevar_A_6, end: _coconut_typevar_A_6) -> MachineT[T.Any, _coconut_typevar_A_6]:  #83 (line in Coconut source)
    """
    enumerateFromTo :: Enum a => a -> a -> Source a
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(source)(enumFromTo(start, end))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumerateFromTo)  #83 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #90 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def unfold(func: _coconut.typing.Callable[[_coconut_typevar_R_0], Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_R_0])]], seed: _coconut_typevar_R_0) -> MachineT[T.Any, _coconut_typevar_A_7]:  #90 (line in Coconut source)
    """
    unfold :: (r -> Maybe (a, r)) -> r -> Source a
    """  #93 (line in Coconut source)
    def _coconut_lambda_builder_0():  #94 (line in Coconut source)
        if TYPE_CHECKING:  #94 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Yield(x, unfold(func, after))) for [x, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #94 (line in Coconut source)
        else:  #94 (line in Coconut source)
            @_coconut_tco  #94 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #94 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
                _coconut_match_check_0 = False  #94 (line in Coconut source)
                if TYPE_CHECKING:  #94 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #94 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_sentinel  #94 (line in Coconut source)
                    x = _coconut_sentinel  #94 (line in Coconut source)
                    after = _coconut_sentinel  #94 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
                if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #94 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #94 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[0]  #94 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut_match_temp_4[1]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_0 = True  #94 (line in Coconut source)
                if _coconut_match_check_0:  #94 (line in Coconut source)
                    x = _coconut_match_set_name_x  #94 (line in Coconut source)
                    after = _coconut_match_set_name_after  #94 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #94 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Later(() => maybe(stopped, (def ((x, after)) => Yield(x, \\unfold(func, after))), func(seed)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #94 (line in Coconut source)
                if _coconut_match_check_0 is False:  #94 (line in Coconut source)
                    raise _coconut_FunctionMatchError('Later(() => maybe(stopped, (def ((x, after)) => Yield(x, \\unfold(func, after))), func(seed)))', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)
                return _coconut_tail_call_of(Yield)(x, unfold(func, after))  #94 (line in Coconut source)

        return _coconut_lambda_0  #94 (line in Coconut source)
    return _coconut_tail_call_of(Later)(lambda: maybe(stopped, (((lambda _coconut_lambda_arg_0: ([(Yield(x, unfold(func, after))) for [x, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0())), func(seed)))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfold)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def unfoldT(func: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> MachineT[T.Any, T.Any]:  #97 (line in Coconut source)
    """
    unfoldT :: Monad m => (r -> m (Maybe (a, r))) -> r -> SourceT m a
    """  #100 (line in Coconut source)
    def _coconut_lambda_builder_1():  #101 (line in Coconut source)
        if TYPE_CHECKING:  #101 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(Yield(x, unfoldT(func, after))) for [x, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #101 (line in Coconut source)
        else:  #101 (line in Coconut source)
            @_coconut_tco  #101 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #101 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)
                _coconut_match_check_1 = False  #101 (line in Coconut source)
                if TYPE_CHECKING:  #101 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #101 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_sentinel  #101 (line in Coconut source)
                    x = _coconut_sentinel  #101 (line in Coconut source)
                    after = _coconut_sentinel  #101 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
                if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #101 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #101 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #101 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut_match_temp_5[1]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_1 = True  #101 (line in Coconut source)
                if _coconut_match_check_1:  #101 (line in Coconut source)
                    x = _coconut_match_set_name_x  #101 (line in Coconut source)
                    after = _coconut_match_set_name_after  #101 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #101 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Later(() => acting(func(seed), maybe$(stopped, (def ((x, after)) => Yield(x, unfoldT(func, after))))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #101 (line in Coconut source)
                if _coconut_match_check_1 is False:  #101 (line in Coconut source)
                    raise _coconut_FunctionMatchError('Later(() => acting(func(seed), maybe$(stopped, (def ((x, after)) => Yield(x, unfoldT(func, after))))))', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)
                return _coconut_tail_call_of(Yield)(x, unfoldT(func, after))  #101 (line in Coconut source)

        return _coconut_lambda_1  #101 (line in Coconut source)
    return _coconut_tail_call_of(Later)(lambda: acting(func(seed), _coconut_lambda_partial(maybe, stopped, (((lambda _coconut_lambda_arg_0: ([(Yield(x, unfoldT(func, after))) for [x, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1())))))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldT)  #97 (line in Coconut source)


__all__ = [  #104 (line in Coconut source)
    "source",  #105 (line in Coconut source)
    "repeated",  #106 (line in Coconut source)
    "cycled",  #107 (line in Coconut source)
    "cap",  #108 (line in Coconut source)
    "plug",  #109 (line in Coconut source)
    "iterated",  #110 (line in Coconut source)
    "replicated",  #111 (line in Coconut source)
    "enumerateFromTo",  #112 (line in Coconut source)
    "unfold",  #113 (line in Coconut source)
    "unfoldT",  #114 (line in Coconut source)
    "Source",  #115 (line in Coconut source)
    "SourceT"]  #116 (line in Coconut source)
