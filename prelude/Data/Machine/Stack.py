#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x58a3eb45

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Data/Machine/Stack.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Machine.Stack: machines that can put things back.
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

from prelude.base.classes import bind  #7 (line in Coconut source)
from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.Data.Machine.Plan import PlanT  #8 (line in Coconut source)
from prelude.Data.Machine.Plan import awaits  #8 (line in Coconut source)
from prelude.Data.Machine.Type import Acting  #9 (line in Coconut source)
from prelude.Data.Machine.Type import Await  #9 (line in Coconut source)
from prelude.Data.Machine.Type import Later  #9 (line in Coconut source)
from prelude.Data.Machine.Type import MachineT  #9 (line in Coconut source)
from prelude.Data.Machine.Type import Yield  #9 (line in Coconut source)
from prelude.Data.Machine.Type import acting  #9 (line in Coconut source)
from prelude.Data.Machine.Type import force  #9 (line in Coconut source)
from prelude.Data.Machine.Type import stopped  #9 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #12 (line in Coconut source)
class _coconut_union_Stack(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #12 (line in Coconut source)
    """
    data Stack a r where
        Push :: a -> Stack a ()
        Pop :: Stack a a
    -- what a machine asks for that can put back what it gets
    """  #18 (line in Coconut source)
    __slots__ = ()  #12 (line in Coconut source)
    if TYPE_CHECKING:  #12 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Stack[_coconut.typing.Any]], ...]]'  #12 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Stack[_coconut.typing.Any]]]'  #12 (line in Coconut source)
    else:  #12 (line in Coconut source)
        _coconut_union_variants = ('Push', 'Pop')  #12 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Stack'))(_coconut_union_Stack)  #12 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    class _coconut_data_fields_Push(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #19 (line in Coconut source)
        __match_args__ = ('x',)  #19 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #19 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    class _coconut_data_fields_Push(_coconut.typing.NamedTuple("Push", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #19 (line in Coconut source)
        __slots__ = ()  #19 (line in Coconut source)
class Push(_coconut_union_Stack[_coconut_typevar_A_0], _coconut_data_fields_Push[_coconut_typevar_A_0], _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('x',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        x: _coconut_typevar_A_0  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #19 (line in Coconut source)
class Pop(_coconut_union_Stack[_coconut_typevar_A_0], _coconut.collections.namedtuple("Pop", ()), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ()  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)



#: pop :: Plan (Stack a) b a
if TYPE_CHECKING:  #12 (line in Coconut source)
    Stack = _coconut.typing.Union[Push[_coconut_typevar_A_0], Pop[_coconut_typevar_A_0]]  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    _coconut_union_Stack.__union_variants__ = (Push, Pop)  #12 (line in Coconut source)
    _coconut_union_Stack.__union__ = _coconut_union_Stack  #12 (line in Coconut source)
    Stack = _coconut_union_Stack  #12 (line in Coconut source)

pop: PlanT[Stack[T.Any], T.Any, T.Any] = awaits(Pop())  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #27 (line in Coconut source)

@_coconut_tco  #27 (line in Coconut source)
def push(x: _coconut_typevar_A_1) -> PlanT[Stack[_coconut_typevar_A_1], T.Any, T.Any]:  #27 (line in Coconut source)
    """
    push :: a -> Plan (Stack a) b ()
    -- puts x back, to be what's next popped
    """  #31 (line in Coconut source)
    return _coconut_tail_call_of(awaits)(Push(x))  #32 (line in Coconut source)


#: peek :: Plan (Stack a) b a
#: -- what pop would give, which is still there
if not TYPE_CHECKING: _coconut_lazy_annotate_def(push)  #27 (line in Coconut source)


peek: PlanT[Stack[T.Any], T.Any, T.Any] = (bind)(pop, (lambda x: (bind)(push(x), (lambda _: pure(x)))))  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #40 (line in Coconut source)

@_coconut_tco  #40 (line in Coconut source)
def stack(up: MachineT[_coconut_typevar_K_0, _coconut_typevar_A_2], down: MachineT[Stack[_coconut_typevar_A_2], _coconut_typevar_O_0]) -> MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]:  #40 (line in Coconut source)
    """
    stack :: Monad m => MachineT m k a -> MachineT m (Stack a) o -> MachineT m k o
    -- gives a machine's outputs to one that can put them back
    """  #44 (line in Coconut source)
    return _coconut_tail_call_of(Later)(lambda: _stack(up, down))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stack)  #40 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def _stack(up: T.Any, down: T.Any) -> T.Any:  #48 (line in Coconut source)
    _coconut_case_match_to_0 = force(down)  #49 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #50 (line in Coconut source)
    if TYPE_CHECKING:  #50 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #50 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #50 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #50 (line in Coconut source)
        x = _coconut_sentinel  #50 (line in Coconut source)
        rest = _coconut_sentinel  #50 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Yield):  #50 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #50 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #50 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #50 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #50 (line in Coconut source)
            _coconut_case_match_check_0 = True  #50 (line in Coconut source)
    if _coconut_case_match_check_0:  #50 (line in Coconut source)
        x = _coconut_match_set_name_x  #50 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #50 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #50 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(x, Later(lambda: _stack(up, rest)))  #51 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #52 (line in Coconut source)
        if TYPE_CHECKING:  #52 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #52 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #52 (line in Coconut source)
            action = _coconut_sentinel  #52 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Acting):  #52 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #52 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_1[0]  #52 (line in Coconut source)
                _coconut_case_match_check_0 = True  #52 (line in Coconut source)
        if _coconut_case_match_check_0:  #52 (line in Coconut source)
            action = _coconut_match_set_name_action  #52 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #52 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_partial(_stack, up))  #53 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #54 (line in Coconut source)
        if TYPE_CHECKING:  #54 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #54 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #54 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #54 (line in Coconut source)
            func = _coconut_sentinel  #54 (line in Coconut source)
            x = _coconut_sentinel  #54 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Await):  #54 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Await, 'Await', 3)  # type: _coconut_matched_fields  #54 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #54 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_2[0]  #54 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_temp_2[1]  #54 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Push):  #54 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Push and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, Push, 'Push', 1)  #54 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #54 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[0]  #54 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #54 (line in Coconut source)
        if _coconut_case_match_check_0:  #54 (line in Coconut source)
            func = _coconut_match_set_name_func  #54 (line in Coconut source)
            x = _coconut_match_set_name_x  #54 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #54 (line in Coconut source)
            return _coconut_tail_call_of(_stack)(Yield(x, up), func(()))  #55 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #56 (line in Coconut source)
        if TYPE_CHECKING:  #56 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #56 (line in Coconut source)
            _coconut_match_set_name_waiting = _coconut_sentinel  #56 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #56 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut_sentinel  #56 (line in Coconut source)
            waiting = _coconut_sentinel  #56 (line in Coconut source)
            func = _coconut_sentinel  #56 (line in Coconut source)
            otherwise = _coconut_sentinel  #56 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Await):  #56 (line in Coconut source)
            _coconut_match_set_name_waiting = _coconut_case_match_to_0  #56 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Await, 'Await', 3)  # type: _coconut_matched_fields  #56 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #56 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_5[0]  #56 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_5[2]  #56 (line in Coconut source)
                _coconut_case_match_check_0 = True  #56 (line in Coconut source)
        if _coconut_case_match_check_0:  #56 (line in Coconut source)
            waiting = _coconut_match_set_name_waiting  #56 (line in Coconut source)
            func = _coconut_match_set_name_func  #56 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #56 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #56 (line in Coconut source)
            _coconut_case_match_to_1 = force(up)  #57 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #58 (line in Coconut source)
            if TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #58 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #58 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_sentinel  #58 (line in Coconut source)
                y = _coconut_sentinel  #58 (line in Coconut source)
                more = _coconut_sentinel  #58 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Yield):  #58 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #58 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_6[0]  #58 (line in Coconut source)
                    _coconut_match_set_name_more = _coconut_match_temp_6[1]  #58 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #58 (line in Coconut source)
            if _coconut_case_match_check_1:  #58 (line in Coconut source)
                y = _coconut_match_set_name_y  #58 (line in Coconut source)
                more = _coconut_match_set_name_more  #58 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #58 (line in Coconut source)
                return _coconut_tail_call_of(_stack)(more, func(y))  #59 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #60 (line in Coconut source)
                if TYPE_CHECKING:  #60 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #60 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_sentinel  #60 (line in Coconut source)
                    _coconut_match_set_name_request = _coconut_sentinel  #60 (line in Coconut source)
                    _coconut_match_set_name_or_else = _coconut_sentinel  #60 (line in Coconut source)
                    use = _coconut_sentinel  #60 (line in Coconut source)
                    request = _coconut_sentinel  #60 (line in Coconut source)
                    or_else = _coconut_sentinel  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Await):  #60 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Await, 'Await', 3)  # type: _coconut_matched_fields  #60 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #60 (line in Coconut source)
                        _coconut_match_set_name_use = _coconut_match_temp_7[0]  #60 (line in Coconut source)
                        _coconut_match_set_name_request = _coconut_match_temp_7[1]  #60 (line in Coconut source)
                        _coconut_match_set_name_or_else = _coconut_match_temp_7[2]  #60 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #60 (line in Coconut source)
                if _coconut_case_match_check_1:  #60 (line in Coconut source)
                    use = _coconut_match_set_name_use  #60 (line in Coconut source)
                    request = _coconut_match_set_name_request  #60 (line in Coconut source)
                    or_else = _coconut_match_set_name_or_else  #60 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #60 (line in Coconut source)
                    return _coconut_tail_call_of(Await)(lambda x: _stack(use(x), waiting), request, Later(lambda: _stack(or_else, waiting)))  #61 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #62 (line in Coconut source)
                if TYPE_CHECKING:  #62 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #62 (line in Coconut source)
                    _coconut_match_set_name_up_action = _coconut_sentinel  #62 (line in Coconut source)
                    up_action = _coconut_sentinel  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Acting):  #62 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_1, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #62 (line in Coconut source)
                        _coconut_match_set_name_up_action = _coconut_match_temp_8[0]  #62 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #62 (line in Coconut source)
                if _coconut_case_match_check_1:  #62 (line in Coconut source)
                    up_action = _coconut_match_set_name_up_action  #62 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #62 (line in Coconut source)
                    return _coconut_tail_call_of(acting)(up_action, _coconut_complex_partial(_stack, {1: waiting}, 2, ()))  #63 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #64 (line in Coconut source)
                return _coconut_tail_call_of(_stack)(stopped, otherwise)  #65 (line in Coconut source)
        else:  #66 (line in Coconut source)
            return stopped  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stack)  #48 (line in Coconut source)


__all__ = [  #70 (line in Coconut source)
    "Stack",  #71 (line in Coconut source)
    "pop",  #72 (line in Coconut source)
    "push",  #73 (line in Coconut source)
    "peek",  #74 (line in Coconut source)
    "stack",  #75 (line in Coconut source)
    "Push",  #76 (line in Coconut source)
    "Pop"]  #77 (line in Coconut source)
