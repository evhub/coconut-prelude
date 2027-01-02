#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc7d480ca

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Copilot/Library/StateMachines.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Copilot.Library.StateMachines: the state that a machine is in, from a table of its transitions.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.enum import fromEnum  #7 (line in Coconut source)
from prelude.Copilot.Language.Operators import asStream  #8 (line in Coconut source)
from prelude.Copilot.Language.Operators import mux  #8 (line in Coconut source)
from prelude.Copilot.Language.Operators import Stream  #8 (line in Coconut source)
from prelude.Copilot.Language.Operators import _coconut_op_U26_U26  #8 (line in Coconut source)
from prelude.Copilot.Language.Operators import _coconut_op_U2b_U2b  #8 (line in Coconut source)
from prelude.Data.Word import Word8  #15 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #18 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    class _coconut_data_fields_StateMachine(_coconut.typing.Tuple['_coconut_typevar_S_0', '_coconut_typevar_S_0', 'Stream[bool]', '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_S_0, Stream[bool], _coconut_typevar_S_0])]', '_coconut_typevar_S_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0]):  #18 (line in Coconut source)
        __match_args__ = ('initial', 'final', 'noInputData', 'transitions', 'bad')  #18 (line in Coconut source)
        def __new__(cls,  #18 (line in Coconut source)
            initial: '_coconut_typevar_S_0',  #19 (line in Coconut source)
            final: '_coconut_typevar_S_0',  #20 (line in Coconut source)
            noInputData: 'Stream[bool]',  #21 (line in Coconut source)
            transitions: '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_S_0, Stream[bool], _coconut_typevar_S_0])]',  #22 (line in Coconut source)
            bad: '_coconut_typevar_S_0'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def initial(self) -> '_coconut_typevar_S_0':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def final(self) -> '_coconut_typevar_S_0':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def noInputData(self) -> 'Stream[bool]':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def transitions(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_S_0, Stream[bool], _coconut_typevar_S_0])]':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def bad(self) -> '_coconut_typevar_S_0':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    class _coconut_data_fields_StateMachine(_coconut.NamedTuple("StateMachine", [("initial", '_coconut_typevar_S_0'), ("final", '_coconut_typevar_S_0'), ("noInputData", 'Stream[bool]'), ("transitions", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_S_0, Stream[bool], _coconut_typevar_S_0])]'), ("bad", '_coconut_typevar_S_0')]), _coconut.typing.Generic[_coconut_typevar_S_0]):  #18 (line in Coconut source)
        __slots__ = ()  #18 (line in Coconut source)
class StateMachine(_coconut_data_fields_StateMachine[_coconut_typevar_S_0], _coconut.typing.Generic[_coconut_typevar_S_0]):  #18 (line in Coconut source)
    """
    type StateMachine a = (a, a, Stream Bool, [(a, Stream Bool, a)], a)
    -- where it starts; where it may stay when there's no input, and when there isn't any; from
    --  which state it goes to which one, and when; and the state for everything else
    """  #29 (line in Coconut source)


    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('initial', 'final', 'noInputData', 'transitions', 'bad')  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        initial: _coconut_typevar_S_0  #18 (line in Coconut source)
        final: _coconut_typevar_S_0  #18 (line in Coconut source)
        noInputData: Stream[bool]  #18 (line in Coconut source)
        transitions: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_S_0, Stream[bool], _coconut_typevar_S_0])]  #18 (line in Coconut source)
        bad: _coconut_typevar_S_0  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (initial, final, noInputData, transitions, bad,) = _coconut.data_field_getters(5)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('initial', 'final', 'noInputData', 'transitions', 'bad'))  #18 (line in Coconut source)

_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #32 (line in Coconut source)

def stateMachine(machine: StateMachine[_coconut_typevar_S_1]) -> Stream[_coconut_typevar_S_1]:  #32 (line in Coconut source)
    """
    stateMachine :: (Eq a, Typed a) => StateMachine a -> Stream a
    """  #35 (line in Coconut source)
    initial, final, noInputData, transitions, bad = machine  #36 (line in Coconut source)
    before: Stream[_coconut_typevar_S_1] = (_coconut_op_U2b_U2b)([initial,], (lambda: state))  #37 (line in Coconut source)
    if TYPE_CHECKING:  #38 (line in Coconut source)
        _coconut_lambda_0 = (lambda rest, _coconut_lambda_arg_1: ([(mux((_coconut_op_U26_U26)((before == start), when), end, rest)) for [start, when, end] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #39 (line in Coconut source)
    else:  #38 (line in Coconut source)
        @_coconut_tco  #38 (line in Coconut source)
        @_coconut_match_params('2 rest, _coconut_match_arg_1')  #38 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)
            if TYPE_CHECKING:  #38 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #38 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #38 (line in Coconut source)
                _coconut_match_set_name_when = _coconut.unmatched  #38 (line in Coconut source)
                _coconut_match_set_name_end = _coconut.unmatched  #38 (line in Coconut source)
                rest = _coconut.unmatched  #39 (line in Coconut source)
                start = _coconut.unmatched  #39 (line in Coconut source)
                when = _coconut.unmatched  #39 (line in Coconut source)
                end = _coconut.unmatched  #39 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rest" not in _coconut_match_kwargs)):  #38 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (rest, (start, when, end))', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_args[0]  #38 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[1]  #38 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 3)):  #38 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (rest, (start, when, end))', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_match_temp_0[0]  #38 (line in Coconut source)
            _coconut_match_set_name_when = _coconut_match_temp_0[1]  #38 (line in Coconut source)
            _coconut_match_set_name_end = _coconut_match_temp_0[2]  #38 (line in Coconut source)
            if _coconut_match_kwargs:  #38 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (rest, (start, when, end))', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #38 (line in Coconut source)
            start = _coconut_match_set_name_start  #38 (line in Coconut source)
            when = _coconut_match_set_name_when  #38 (line in Coconut source)
            end = _coconut_match_set_name_end  #38 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #38 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (rest, (start, when, end))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #38 (line in Coconut source)
            return _coconut_tail_call_of(mux)((_coconut_op_U26_U26)((before == start), when), end, rest)  #39 (line in Coconut source)

    state: Stream[_coconut_typevar_S_1] = reduce(  #38 (line in Coconut source)
        (((lambda rest, _coconut_lambda_arg_1: ([(mux((_coconut_op_U26_U26)((before == start), when), end, rest)) for [start, when, end] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #39 (line in Coconut source)
        transitions[::-1],  #40 (line in Coconut source)
        mux((_coconut_op_U26_U26)((before == final), noInputData), asStream(before.streamType, final), bad))  #41 (line in Coconut source)
    return state  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stateMachine)  #32 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def stateMachineEnum(machine: StateMachine[T.Any], tp: T.Any=Word8) -> Stream[T.Any]:  #46 (line in Coconut source)
    """
    stateMachineEnum :: (Eq b, Typed b, Num b, Enum a) => StateMachine a -> Stream b
    -- whose states are of any type with an instance of Enum, and numbers in the stream
    """  #50 (line in Coconut source)
    _coconut_where_number_0 = lambda x: tp(fromEnum(x))  #58 (line in Coconut source)


    return _coconut_tail_call_of(stateMachine)(StateMachine(  #51 (line in Coconut source)
        _coconut_where_number_0(machine.initial),  #52 (line in Coconut source)
        _coconut_where_number_0(machine.final),  #53 (line in Coconut source)
        machine.noInputData,  #54 (line in Coconut source)
        [(_coconut_where_number_0(start), when, _coconut_where_number_0(end)) for start, when, end in machine.transitions],  #55 (line in Coconut source)
        _coconut_where_number_0(machine.bad)))  #56 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stateMachineEnum)  #46 (line in Coconut source)


__all__ = [  #61 (line in Coconut source)
    "StateMachine",  #62 (line in Coconut source)
    "stateMachine",  #63 (line in Coconut source)
    "stateMachineEnum"]  #64 (line in Coconut source)
