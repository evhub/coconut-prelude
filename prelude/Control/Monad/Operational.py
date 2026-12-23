#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x577a094b

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Control/Monad/Operational.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Operational (the operational package): a monad made from a list
of instructions, whose meaning an interpreter gives.

    union StackInstr:
        data Push(x: int)
        data Pop()

    def push(x) = singleton(Push(x))
    pop = singleton(Pop())

    @do
    async def add():
        x = await pop
        y = await pop
        return push(x + y)

    case def interpret:
        type(program: ProgramView, stack: int[]) -> int[]
        case(Return(_), stack) = stack
        case(Then(Push(x), k), stack) = interpret(view(k(())), [x, *stack])
        case(Then(Pop(), k), [x] + stack) = interpret(view(k(x)), stack)

    interpret(view(add()), [2, 3]) == [5]

An instruction is any value, and a program is told its result by whatever
interprets it. view(program) is the program's first step: Return(x) if it's
over, or Then(instruction, k) (Haskell's :>>=), where k gives the rest of the
program from the instruction's result. A ProgramT also has a monad below it,
whose actions lift puts in between the instructions. Unlike with
Control.Monad.Free, instructions don't have to be functors.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #34 (line in Coconut source)
    import typing as T  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    try:  #34 (line in Coconut source)
        T = _coconut.typing  #34 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #34 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #34 (line in Coconut source)

from prelude.base.classes import Monadic  #36 (line in Coconut source)
from prelude.base.classes import Pure  #36 (line in Coconut source)
from prelude.base.classes import asActionOf  #36 (line in Coconut source)
from prelude.base.classes import bind  #36 (line in Coconut source)
from prelude.base.classes import liftIO  #36 (line in Coconut source)
from prelude.base.classes import pure  #36 (line in Coconut source)
from prelude.base.trampoline import Bind  #37 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #38 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #38 (line in Coconut source)


class _Instr(_coconut.typing.NamedTuple("_Instr", [("instr", 'T.Any')])):  #41 (line in Coconut source)
    """An instruction, as what a ProgramT does."""  #42 (line in Coconut source)


    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('instr',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        instr: T.Any  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instr,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instr',))  #41 (line in Coconut source)

_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #55 (line in Coconut source)
if TYPE_CHECKING:  #45 (line in Coconut source)
    class _coconut_data_fields_ProgramT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #45 (line in Coconut source)
        __match_args__ = ('action',)  #45 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'ProgramT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def action(self) -> 'T.Any':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    class _coconut_data_fields_ProgramT(_coconut.typing.NamedTuple("ProgramT", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #45 (line in Coconut source)
        __slots__ = ()  #45 (line in Coconut source)
class ProgramT(_coconut_data_fields_ProgramT[_coconut_typevar_I_0, _coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #45 (line in Coconut source)
    """
    data ProgramT instr m a
    -- a program of instructions, and of the actions of a monad m
    """  #49 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('action',)  #45 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        action: T.Any  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

    @staticmethod  #50 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> ProgramT[T.Any, T.Any, _coconut_typevar_B_0]:  #51 (line in Coconut source)
        return ProgramT(Pure(x))  #51 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> ProgramT[_coconut_typevar_I_0, _coconut_typevar_M_0, _coconut_typevar_B_1]:  #53 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda a: ProgramT(Pure(func(a))))  #53 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], ProgramT[_coconut_typevar_I_0, _coconut_typevar_M_0, _coconut_typevar_B_2]]) -> ProgramT[_coconut_typevar_I_0, _coconut_typevar_M_0, _coconut_typevar_B_2]:  #55 (line in Coconut source)
        return ProgramT(Bind(self, func))  #55 (line in Coconut source)


    @staticmethod  #57 (line in Coconut source)
    def __lift__(m: T.Any) -> ProgramT:  #58 (line in Coconut source)
        return ProgramT(m)  #58 (line in Coconut source)


    @staticmethod  #60 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ProgramT:  #61 (line in Coconut source)
        return ProgramT(liftIO(io))  #61 (line in Coconut source)


    def __repr__(self) -> str:  #63 (line in Coconut source)
        return "<ProgramT>"  #63 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #63 (line in Coconut source)

_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #66 (line in Coconut source)
if TYPE_CHECKING:  #66 (line in Coconut source)
    Program = _coconut.TypeAliasType("Program", 'ProgramT[_coconut_typevar_I_1, Identity, _coconut_typevar_A_1]', type_params=(_coconut_typevar_I_1, _coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    Program = _coconut_type_alias('Program', 'ProgramT[_coconut_typevar_I_1, Identity, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_I_1, _coconut_typevar_A_1,))  #66 (line in Coconut source)



_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #69 (line in Coconut source)
_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #69 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #69 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_ProgramViewT: 'ProgramViewT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]'  #69 (line in Coconut source)
class _coconut_union_ProgramViewT(_coconut.union_base, Monadic[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]):  #69 (line in Coconut source)
    """
    data ProgramViewT instr m a where
        Return :: a -> ProgramViewT instr m a
        (:>>=) :: instr b -> (b -> ProgramT instr m a) -> ProgramViewT instr m a
    -- the first step of a program (Then is Haskell's :>>=)
    """  #75 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    if TYPE_CHECKING:  #69 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ProgramViewT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #69 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ProgramViewT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #69 (line in Coconut source)
    else:  #69 (line in Coconut source)
        _coconut_union_variants = ('Return', 'Then')  #69 (line in Coconut source)

    @staticmethod  #80 (line in Coconut source)
    def __pure__(x: T.Any) -> ProgramViewT:  #81 (line in Coconut source)
        return Return(x)  #81 (line in Coconut source)


    @_coconut_tco  #83 (line in Coconut source)
    def __fmap__(self: _coconut.typing.Union[Return[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2], Then[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> ProgramViewT:  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(_coconut_base_compose(func, (Return, 0, False)))  #83 (line in Coconut source)


    if TYPE_CHECKING:  #85 (line in Coconut source)
        @_coconut_tco  #85 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[Return[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2], Then[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> ProgramViewT:  # pyright: ignore[reportGeneralTypeIssues]  #85 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #85 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: _coconut.typing.Union[Return[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2], Then[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #85 (line in Coconut source)
            if _coconut.isinstance(self, Return) or _coconut.isinstance(self, Then):  #85 (line in Coconut source)
                pass  #85 (line in Coconut source)
            else:  #85 (line in Coconut source)
                _coconut.match_must_be_total(self)  #85 (line in Coconut source)

    else:  #85 (line in Coconut source)
        @_coconut_tco  #85 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'ProgramViewT'}, classdict=_coconut.locals())  #86 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #85 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #85 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #85 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #85 (line in Coconut source)
            if not _coconut_match_check_0:  #87 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
                if TYPE_CHECKING:  #87 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #87 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #87 (line in Coconut source)
                    x = _coconut_sentinel  #87 (line in Coconut source)
                    func = _coconut_sentinel  #87 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #87 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #87 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Return):  #87 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Return, 'Return', 1)  #87 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #87 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #87 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #87 (line in Coconut source)
                            if not _coconut_match_kwargs:  #87 (line in Coconut source)
                                _coconut_match_check_0 = True  #87 (line in Coconut source)
                if _coconut_match_check_0:  #87 (line in Coconut source)
                    x = _coconut_match_set_name_x  #87 (line in Coconut source)
                    func = _coconut_match_set_name_func  #87 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #87 (line in Coconut source)

            if not _coconut_match_check_0:  #88 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #88 (line in Coconut source)
                if TYPE_CHECKING:  #88 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #88 (line in Coconut source)
                    _coconut_match_set_name_instr = _coconut_sentinel  #88 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_sentinel  #88 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #88 (line in Coconut source)
                    instr = _coconut_sentinel  #88 (line in Coconut source)
                    cont = _coconut_sentinel  #88 (line in Coconut source)
                    func = _coconut_sentinel  #88 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #88 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #88 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Then):  #88 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, Then, 'Then', 2)  #88 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #88 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #88 (line in Coconut source)
                            _coconut_match_set_name_instr = _coconut_match_temp_5[0]  #88 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_match_temp_5[1]  #88 (line in Coconut source)
                            if not _coconut_match_kwargs:  #88 (line in Coconut source)
                                _coconut_match_check_0 = True  #88 (line in Coconut source)
                if _coconut_match_check_0:  #88 (line in Coconut source)
                    instr = _coconut_match_set_name_instr  #88 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #88 (line in Coconut source)
                    func = _coconut_match_set_name_func  #88 (line in Coconut source)

                    return Then(instr, lambda x: cont(x).__bind__(_coconut_forward_compose(func, unviewT)))  #88 (line in Coconut source)



            if _coconut_match_check_0 is False:  #85 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__:', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #69 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ProgramViewT'))(_coconut_union_ProgramViewT)  #69 (line in Coconut source)
if TYPE_CHECKING:  #76 (line in Coconut source)
    class _coconut_data_fields_Return(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]):  #76 (line in Coconut source)
        __match_args__ = ('x',)  #76 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_2') -> 'Return[_coconut.typing.Any, _coconut.typing.Any, _coconut_typevar_A_2]':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
        @_coconut.property  #76 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_2':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    class _coconut_data_fields_Return(_coconut.typing.NamedTuple("Return", [("x", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]):  #76 (line in Coconut source)
        __slots__ = ()  #76 (line in Coconut source)
class Return(_coconut_union_ProgramViewT[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2], _coconut_data_fields_Return[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2], _coconut.union_variant, Monadic[_coconut_typevar_A_2]):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('x',)  #76 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #76 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #76 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        x: _coconut_typevar_A_2  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #76 (line in Coconut source)
if TYPE_CHECKING:  #77 (line in Coconut source)
    class _coconut_data_fields_Then(_coconut.typing.Tuple['_coconut_typevar_I_2', '_coconut.typing.Callable[[T.Any], ProgramT[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]):  #77 (line in Coconut source)
        __match_args__ = ('instr', 'cont')  #77 (line in Coconut source)
        def __new__(cls, instr: '_coconut_typevar_I_2', cont: '_coconut.typing.Callable[[T.Any], ProgramT[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]]'):  #77 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def instr(self) -> '_coconut_typevar_I_2':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def cont(self) -> '_coconut.typing.Callable[[T.Any], ProgramT[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]]':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    class _coconut_data_fields_Then(_coconut.typing.NamedTuple("Then", [("instr", '_coconut_typevar_I_2'), ("cont", '_coconut.typing.Callable[[T.Any], ProgramT[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]]')]), _coconut.typing.Generic[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]):  #77 (line in Coconut source)
        __slots__ = ()  #77 (line in Coconut source)
class Then(_coconut_union_ProgramViewT[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2], _coconut_data_fields_Then[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2], _coconut.union_variant, Monadic[_coconut_typevar_A_2]):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('instr', 'cont')  #77 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #77 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #77 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        instr: _coconut_typevar_I_2  #77 (line in Coconut source)
        cont: _coconut.typing.Callable[[T.Any], ProgramT[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]]  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instr, cont,) = _coconut.data_field_getters(2)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instr', 'cont'))  #77 (line in Coconut source)

if TYPE_CHECKING:  #69 (line in Coconut source)
    ProgramViewT = _coconut.typing.Union[Return[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2], Then[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]]  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    _coconut_union_ProgramViewT.__union_variants__ = (Return, Then)  #69 (line in Coconut source)
    _coconut_union_ProgramViewT.__union__ = _coconut_union_ProgramViewT  #69 (line in Coconut source)
    ProgramViewT = _coconut_union_ProgramViewT  #69 (line in Coconut source)

_coconut_typevar_I_3 = _coconut.typing.TypeVar("_coconut_typevar_I_3", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #91 (line in Coconut source)
if TYPE_CHECKING:  #91 (line in Coconut source)
    ProgramView = _coconut.TypeAliasType("ProgramView", 'ProgramViewT[_coconut_typevar_I_3, Identity, _coconut_typevar_A_3]', type_params=(_coconut_typevar_I_3, _coconut_typevar_A_3,))  # type: _coconut.typing.TypeAlias  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    ProgramView = _coconut_type_alias('ProgramView', 'ProgramViewT[_coconut_typevar_I_3, Identity, _coconut_typevar_A_3]', _coconut.globals(), None, None, (_coconut_typevar_I_3, _coconut_typevar_A_3,))  #91 (line in Coconut source)


if TYPE_CHECKING:  #93 (line in Coconut source)
    _Stack = _coconut.TypeAliasType("_Stack", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #93 (line in Coconut source)



class _Lifted(_coconut.typing.NamedTuple("_Lifted", [("action", 'T.Any'), ("conts", '_Stack')])):  #96 (line in Coconut source)
    """A program that has got to an action of the monad below it."""  #97 (line in Coconut source)


    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('action', 'conts')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        action: T.Any  #96 (line in Coconut source)
        conts: _Stack  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action, conts,) = _coconut.data_field_getters(2)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action', 'conts'))  #96 (line in Coconut source)

class _Rest(_coconut.typing.NamedTuple("_Rest", [("conts", '_Stack')])):  #100 (line in Coconut source)
    """The rest of a program, as a continuation."""  #101 (line in Coconut source)

    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('conts',)  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        conts: _Stack  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (conts,) = _coconut.data_field_getters(1)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)

    def __call__(self, x: T.Any) -> ProgramT:  #103 (line in Coconut source)
        return ProgramT(Bind(ProgramT(Pure(x)), self))  #103 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('conts',))  #103 (line in Coconut source)

_nullProgram: ProgramT = ProgramT(Pure(()))  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def _asProgram(m: T.Any) -> ProgramT:  #109 (line in Coconut source)
    if (isinstance)(m, ProgramT):  #109 (line in Coconut source)
        return m  #109 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullProgram)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asProgram)  #109 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def _advance(m: ProgramT, conts: _Stack) -> _coconut.typing.Union[ProgramViewT, _Lifted]:  #112 (line in Coconut source)
    while True:  #112 (line in Coconut source)
        _coconut_case_match_to_0 = m.action  #113 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #114 (line in Coconut source)
        if TYPE_CHECKING:  #114 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #114 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #114 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #114 (line in Coconut source)
            inner = _coconut_sentinel  #114 (line in Coconut source)
            cont = _coconut_sentinel  #114 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Bind):  #114 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #114 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #114 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_6[0]  #114 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_6[1]  #114 (line in Coconut source)
                _coconut_case_match_check_0 = True  #114 (line in Coconut source)
        if _coconut_case_match_check_0:  #114 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #114 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #114 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #114 (line in Coconut source)
            try:  #115 (line in Coconut source)
                _coconut_tre_check_0 = _advance is _coconut_recursive_func_0  #115 (line in Coconut source)
            except _coconut.NameError:  #115 (line in Coconut source)
                _coconut_tre_check_0 = False  #115 (line in Coconut source)
            if _coconut_tre_check_0:  #115 (line in Coconut source)
                (m, conts,) = (_asProgram(inner), (cont, conts),)  #115 (line in Coconut source)
                continue  #115 (line in Coconut source)
            else:  #115 (line in Coconut source)
                return _coconut_tail_call_of(_advance)(_asProgram(inner), (cont, conts))  #115 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #116 (line in Coconut source)
                _coconut_match_set_name_instr = _coconut_sentinel  #116 (line in Coconut source)
                instr = _coconut_sentinel  #116 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Instr):  #116 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Instr and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Instr, '_Instr', 1)  #116 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #116 (line in Coconut source)
                    _coconut_match_set_name_instr = _coconut_match_temp_7[0]  #116 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_case_match_check_0:  #116 (line in Coconut source)
                instr = _coconut_match_set_name_instr  #116 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #116 (line in Coconut source)
                return Then(instr, _Rest(conts))  #117 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #118 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #118 (line in Coconut source)
                x = _coconut_sentinel  #118 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Pure):  #118 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #118 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8[0]  #118 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_case_match_check_0:  #118 (line in Coconut source)
                x = _coconut_match_set_name_x  #118 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #118 (line in Coconut source)
                return _coconut_tail_call_of(_apply)(x, conts)  #119 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #120 (line in Coconut source)
            if TYPE_CHECKING:  #120 (line in Coconut source)
                action = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #120 (line in Coconut source)
                try: assert not _coconut.isinstance(_coconut_case_match_to_0, (_coconut.unhandled_data_type(Bind, 2)[0] or Bind, _Instr, _coconut.unhandled_data_type(Pure, 1)[0] or Pure))  #120 (line in Coconut source)
                finally: pass  #120 (line in Coconut source)
            action = _coconut_case_match_to_0  #120 (line in Coconut source)
            return _Lifted(action, conts)  #121 (line in Coconut source)
        return None  #112 (line in Coconut source)

_coconut_recursive_func_0 = _advance  #112 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance)  #112 (line in Coconut source)


if TYPE_CHECKING:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    def _apply(x: T.Any, conts: _Stack) -> _coconut.typing.Union[ProgramViewT, _Lifted]:  #124 (line in Coconut source)
        """The rest of the program, given x."""  #124 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    @_coconut_match_params('0 x, conts', {"x": 'T.Any', "conts": '_Stack', "return": '_coconut.typing.Union[ProgramViewT, _Lifted]'})  #125 (line in Coconut source)
    def _apply(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)
        """The rest of the program, given x."""  #124 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #124 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #124 (line in Coconut source)
        while True:  #124 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #124 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)

            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #124 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #124 (line in Coconut source)
            if not _coconut_match_check_1:  #127 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
                if TYPE_CHECKING:  #127 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #127 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_sentinel  #127 (line in Coconut source)
                    x = _coconut_sentinel  #127 (line in Coconut source)
                    conts = _coconut_sentinel  #127 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("conts" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #127 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("conts")  #127 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #127 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_match_temp_10  #127 (line in Coconut source)
                    if not _coconut_match_kwargs:  #127 (line in Coconut source)
                        _coconut_match_check_1 = True  #127 (line in Coconut source)
                if _coconut_match_check_1:  #127 (line in Coconut source)
                    x = _coconut_match_set_name_x  #127 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #127 (line in Coconut source)
                    if not conts:  #127 (line in Coconut source)

                        return Return(x)  #127 (line in Coconut source)
                    else:  #127 (line in Coconut source)
                        _coconut_match_check_1 = False  #127 (line in Coconut source)

            if not _coconut_match_check_1:  #128 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #128 (line in Coconut source)
                if TYPE_CHECKING:  #128 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #128 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #128 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_sentinel  #128 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #128 (line in Coconut source)
                    x = _coconut_sentinel  #128 (line in Coconut source)
                    inner = _coconut_sentinel  #128 (line in Coconut source)
                    rest = _coconut_sentinel  #128 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #128 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #128 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #128 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #128 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[0]  #128 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_11[1]  #128 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, _Rest):  #128 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _Rest and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, _Rest, '_Rest', 1)  #128 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #128 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_match_temp_13[0]  #128 (line in Coconut source)
                                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                                    _coconut_match_check_1 = True  #128 (line in Coconut source)
                if _coconut_match_check_1:  #128 (line in Coconut source)
                    x = _coconut_match_set_name_x  #128 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #128 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #128 (line in Coconut source)
                    if not inner:  #128 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #128 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _apply:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #128 (line in Coconut source)

                        try:  #128 (line in Coconut source)
                            _coconut_tre_check_0 = _apply is _coconut_recursive_func_1  #128 (line in Coconut source)
                        except _coconut.NameError:  #128 (line in Coconut source)
                            _coconut_tre_check_0 = False  #128 (line in Coconut source)
                        if _coconut_tre_check_0:  #128 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x, rest)  #128 (line in Coconut source)
                            continue  #128 (line in Coconut source)
                        else:  #128 (line in Coconut source)
                            return _coconut_tail_call_of(_apply)(x, rest)  #128 (line in Coconut source)

                    else:  #128 (line in Coconut source)
                        _coconut_match_check_1 = False  #128 (line in Coconut source)

            if not _coconut_match_check_1:  #129 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #129 (line in Coconut source)
                if TYPE_CHECKING:  #129 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #129 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #129 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_sentinel  #129 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #129 (line in Coconut source)
                    x = _coconut_sentinel  #129 (line in Coconut source)
                    inner = _coconut_sentinel  #129 (line in Coconut source)
                    rest = _coconut_sentinel  #129 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #129 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #129 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #129 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2):  #129 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14[0]  #129 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_14[1]  #129 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_15, _Rest):  #129 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is _Rest and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, _Rest, '_Rest', 1)  #129 (line in Coconut source)
                            if _coconut_match_temp_16 is not None:  #129 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_match_temp_16[0]  #129 (line in Coconut source)
                                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                                    _coconut_match_check_1 = True  #129 (line in Coconut source)
                if _coconut_match_check_1:  #129 (line in Coconut source)
                    x = _coconut_match_set_name_x  #129 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #129 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #129 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #129 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _apply:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)

                    try:  #129 (line in Coconut source)
                        _coconut_tre_check_0 = _apply is _coconut_recursive_func_1  #129 (line in Coconut source)
                    except _coconut.NameError:  #129 (line in Coconut source)
                        _coconut_tre_check_0 = False  #129 (line in Coconut source)
                    if _coconut_tre_check_0:  #129 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x, (inner[0], (_Rest(inner[1]), rest)))  #129 (line in Coconut source)
                        continue  #129 (line in Coconut source)
                    else:  #129 (line in Coconut source)
                        return _coconut_tail_call_of(_apply)(x, (inner[0], (_Rest(inner[1]), rest)))  #129 (line in Coconut source)


            if not _coconut_match_check_1:  #130 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #130 (line in Coconut source)
                if TYPE_CHECKING:  #130 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #130 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #130 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_sentinel  #130 (line in Coconut source)
                    x = _coconut_sentinel  #130 (line in Coconut source)
                    conts = _coconut_sentinel  #130 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("conts" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #130 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("conts")  #130 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17  #130 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_match_temp_18  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_1 = True  #130 (line in Coconut source)
                if _coconut_match_check_1:  #130 (line in Coconut source)
                    x = _coconut_match_set_name_x  #130 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #130 (line in Coconut source)

                    return _coconut_tail_call_of(_advance)(_asProgram(conts[0](x)), conts[1])  #130 (line in Coconut source)



            if _coconut_match_check_1 is False:  #124 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _apply:', _coconut_match_args, _coconut_match_kwargs)  #124 (line in Coconut source)
            return None  #124 (line in Coconut source)

    _coconut_recursive_func_1 = _apply  #124 (line in Coconut source)



def singleton(instr: T.Any) -> ProgramT[T.Any, T.Any, T.Any]:  #133 (line in Coconut source)
    """
    singleton :: instr a -> ProgramT instr m a
    -- the program of one instruction
    """  #137 (line in Coconut source)
    return ProgramT(_Instr(instr))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #133 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def view(m: T.Any) -> ProgramView[T.Any, T.Any]:  #141 (line in Coconut source)
    """
    view :: Program instr a -> ProgramView instr a
    -- the program's first step
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(_through)(_advance(_asProgram(m), ()))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(view)  #141 (line in Coconut source)


if TYPE_CHECKING:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def _through(step: _coconut.typing.Union[ProgramViewT, _Lifted]) -> ProgramViewT:  #149 (line in Coconut source)
        """Does a Program's lifted actions, which are Identity's."""  #149 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #149 (line in Coconut source)
else:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    @_coconut_match_params('0 step', {"step": '_coconut.typing.Union[ProgramViewT, _Lifted]', "return": 'ProgramViewT'})  #150 (line in Coconut source)
    def _through(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)
        """Does a Program's lifted actions, which are Identity's."""  #149 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #149 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #149 (line in Coconut source)
        while True:  #149 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #149 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #149 (line in Coconut source)

            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #149 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
            if not _coconut_match_check_2:  #152 (line in Coconut source)
                if TYPE_CHECKING:  #152 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_sentinel  #152 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_sentinel  #152 (line in Coconut source)
                    action = _coconut_sentinel  #152 (line in Coconut source)
                    conts = _coconut_sentinel  #152 (line in Coconut source)
                if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #152 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, _Lifted):  #152 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Lifted and _coconut.len(_coconut_match_temp_19) == 2 else _coconut_match_data_fields(_coconut_match_temp_19, _Lifted, '_Lifted', 2)  #152 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #152 (line in Coconut source)
                            _coconut_match_set_name_action = _coconut_match_temp_20[0]  #152 (line in Coconut source)
                            _coconut_match_set_name_conts = _coconut_match_temp_20[1]  #152 (line in Coconut source)
                            if not _coconut_match_kwargs:  #152 (line in Coconut source)
                                _coconut_match_check_2 = True  #152 (line in Coconut source)
                if _coconut_match_check_2:  #152 (line in Coconut source)
                    action = _coconut_match_set_name_action  #152 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #152 (line in Coconut source)

                    try:  #152 (line in Coconut source)
                        _coconut_tre_check_0 = _through is _coconut_recursive_func_2  #152 (line in Coconut source)
                    except _coconut.NameError:  #152 (line in Coconut source)
                        _coconut_tre_check_0 = False  #152 (line in Coconut source)
                    if _coconut_tre_check_0:  #152 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(_apply(runIdentity((asActionOf)(action, Identity(None))), conts))  #152 (line in Coconut source)
                        continue  #152 (line in Coconut source)
                    else:  #152 (line in Coconut source)
                        return _coconut_tail_call_of(_through)(_apply(runIdentity((asActionOf)(action, Identity(None))), conts))  #152 (line in Coconut source)


            if not _coconut_match_check_2:  #153 (line in Coconut source)
                if TYPE_CHECKING:  #153 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #153 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_sentinel  #153 (line in Coconut source)
                    step = _coconut_sentinel  #153 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("step" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("step")  #153 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_21  #153 (line in Coconut source)
                    if not _coconut_match_kwargs:  #153 (line in Coconut source)
                        _coconut_match_check_2 = True  #153 (line in Coconut source)
                if _coconut_match_check_2:  #153 (line in Coconut source)
                    step = _coconut_match_set_name_step  #153 (line in Coconut source)

                    return step  #153 (line in Coconut source)



            if _coconut_match_check_2 is False:  #149 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _through:', _coconut_match_args, _coconut_match_kwargs)  #149 (line in Coconut source)
            return None  #149 (line in Coconut source)

    _coconut_recursive_func_2 = _through  #149 (line in Coconut source)



@_coconut_tco  #156 (line in Coconut source)
def viewT(m: T.Any) -> T.Any:  #156 (line in Coconut source)
    """
    viewT :: Monad m => ProgramT instr m a -> m (ProgramViewT instr m a)
    -- does the actions before the program's first instruction
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(_viewed)(_advance(_asProgram(m), ()))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewT)  #156 (line in Coconut source)


if TYPE_CHECKING:  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    def _viewed(step: _coconut.typing.Union[ProgramViewT, _Lifted]) -> T.Any:  #164 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #164 (line in Coconut source)
else:  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    @_coconut_match_params('0 step', {"step": '_coconut.typing.Union[ProgramViewT, _Lifted]', "return": 'T.Any'})  #165 (line in Coconut source)
    def _viewed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #164 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #164 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #164 (line in Coconut source)

        if TYPE_CHECKING:  #164 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #164 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #164 (line in Coconut source)
        if not _coconut_match_check_3:  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #166 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut_sentinel  #166 (line in Coconut source)
                action = _coconut_sentinel  #166 (line in Coconut source)
                conts = _coconut_sentinel  #166 (line in Coconut source)
            if _coconut_match_args_len == 1:  #166 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, _Lifted):  #166 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is _Lifted and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, _Lifted, '_Lifted', 2)  #166 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #166 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_23[0]  #166 (line in Coconut source)
                        _coconut_match_set_name_conts = _coconut_match_temp_23[1]  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_3 = True  #166 (line in Coconut source)
            if _coconut_match_check_3:  #166 (line in Coconut source)
                action = _coconut_match_set_name_action  #166 (line in Coconut source)
                conts = _coconut_match_set_name_conts  #166 (line in Coconut source)

                return _coconut_tail_call_of((bind))(action, (lambda x: _viewed(_apply(x, conts))))  #166 (line in Coconut source)

        if not _coconut_match_check_3:  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #167 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_sentinel  #167 (line in Coconut source)
                step = _coconut_sentinel  #167 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("step" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("step")  #167 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_temp_24  #167 (line in Coconut source)
                if not _coconut_match_kwargs:  #167 (line in Coconut source)
                    _coconut_match_check_3 = True  #167 (line in Coconut source)
            if _coconut_match_check_3:  #167 (line in Coconut source)
                step = _coconut_match_set_name_step  #167 (line in Coconut source)

                return _coconut_tail_call_of(pure)(step)  #167 (line in Coconut source)



        if _coconut_match_check_3 is False:  #164 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _viewed:', _coconut_match_args, _coconut_match_kwargs)  #164 (line in Coconut source)




if TYPE_CHECKING:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    def unviewT(step: T.Any) -> ProgramT:  #170 (line in Coconut source)
        """
    unviewT :: Monad m => ProgramViewT instr m a -> ProgramT instr m a
    -- the program that starts with a step
    """  #170 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #170 (line in Coconut source)
else:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    @_coconut_match_params('0 step', {"step": 'T.Any', "return": 'ProgramT'})  #174 (line in Coconut source)
    def unviewT(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #170 (line in Coconut source)
        """
    unviewT :: Monad m => ProgramViewT instr m a -> ProgramT instr m a
    -- the program that starts with a step
    """  #170 (line in Coconut source)
        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #170 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #170 (line in Coconut source)
        while True:  #170 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #170 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #170 (line in Coconut source)

            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #170 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #170 (line in Coconut source)
            if not _coconut_match_check_4:  #176 (line in Coconut source)
                if TYPE_CHECKING:  #176 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #176 (line in Coconut source)
                    x = _coconut_sentinel  #176 (line in Coconut source)
                if _coconut_match_args_len == 1:  #176 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #176 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, Return):  #176 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_25, Return, 'Return', 1)  #176 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #176 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_26[0]  #176 (line in Coconut source)
                            if not _coconut_match_kwargs:  #176 (line in Coconut source)
                                _coconut_match_check_4 = True  #176 (line in Coconut source)
                if _coconut_match_check_4:  #176 (line in Coconut source)
                    x = _coconut_match_set_name_x  #176 (line in Coconut source)

                    return ProgramT(Pure(x))  #176 (line in Coconut source)

            if not _coconut_match_check_4:  #177 (line in Coconut source)
                if TYPE_CHECKING:  #177 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #177 (line in Coconut source)
                    _coconut_match_set_name_instr = _coconut_sentinel  #177 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_sentinel  #177 (line in Coconut source)
                    instr = _coconut_sentinel  #177 (line in Coconut source)
                    cont = _coconut_sentinel  #177 (line in Coconut source)
                if _coconut_match_args_len == 1:  #177 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #177 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, Then):  #177 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_27, Then, 'Then', 2)  #177 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #177 (line in Coconut source)
                            _coconut_match_set_name_instr = _coconut_match_temp_28[0]  #177 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_match_temp_28[1]  #177 (line in Coconut source)
                            if not _coconut_match_kwargs:  #177 (line in Coconut source)
                                _coconut_match_check_4 = True  #177 (line in Coconut source)
                if _coconut_match_check_4:  #177 (line in Coconut source)
                    instr = _coconut_match_set_name_instr  #177 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #177 (line in Coconut source)

                    return _coconut_tail_call_of(singleton(instr).__bind__)(cont)  #177 (line in Coconut source)

            if not _coconut_match_check_4:  #178 (line in Coconut source)
                if TYPE_CHECKING:  #178 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #178 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_sentinel  #178 (line in Coconut source)
                    step = _coconut_sentinel  #178 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("step" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("step")  #178 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_29  #178 (line in Coconut source)
                    if not _coconut_match_kwargs:  #178 (line in Coconut source)
                        _coconut_match_check_4 = True  #178 (line in Coconut source)
                if _coconut_match_check_4:  #178 (line in Coconut source)
                    step = _coconut_match_set_name_step  #178 (line in Coconut source)

                    try:  #178 (line in Coconut source)
                        _coconut_tre_check_0 = unviewT is _coconut_recursive_func_3  #178 (line in Coconut source)
                    except _coconut.NameError:  #178 (line in Coconut source)
                        _coconut_tre_check_0 = False  #178 (line in Coconut source)
                    if _coconut_tre_check_0:  #178 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2((asActionOf)(step, Return(None)))  #178 (line in Coconut source)
                        continue  #178 (line in Coconut source)
                    else:  #178 (line in Coconut source)
                        return _coconut_tail_call_of(unviewT)((asActionOf)(step, Return(None)))  #178 (line in Coconut source)




            if _coconut_match_check_4 is False:  #170 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def unviewT:', _coconut_match_args, _coconut_match_kwargs)  #170 (line in Coconut source)
            return None  #170 (line in Coconut source)

    _coconut_recursive_func_3 = unviewT  #170 (line in Coconut source)



@_coconut_tco  #181 (line in Coconut source)
def interpretWithMonad(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #181 (line in Coconut source)
    """
    interpretWithMonad :: Monad m => (forall a. instr a -> m a) -> Program instr b -> m b
    -- does each instruction as an action of a monad
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(_interpret)(func, _coconut_partial(interpretWithMonad, func), view(m))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretWithMonad)  #181 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def interpretWithMonadT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #189 (line in Coconut source)
    """
    interpretWithMonadT :: Monad m => (forall x. instr x -> m x) -> ProgramT instr m a -> m a
    -- does each instruction as an action of the monad below the program
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of((bind))(viewT(m), _coconut_partial(_interpret, func, _coconut_partial(interpretWithMonadT, func)))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretWithMonadT)  #189 (line in Coconut source)


if TYPE_CHECKING:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    def _interpret(func: _coconut.typing.Callable[[T.Any], T.Any], go: _coconut.typing.Callable[[T.Any], T.Any], step: ProgramViewT) -> T.Any:  #197 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #197 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(func: _coconut.typing.Callable[[T.Any], T.Any], go: _coconut.typing.Callable[[T.Any], T.Any], step: ProgramViewT) -> None:  #197 (line in Coconut source)
        if _coconut.isinstance(step, Return) or _coconut.isinstance(step, Then):  #197 (line in Coconut source)
            pass  #197 (line in Coconut source)
        else:  #197 (line in Coconut source)
            _coconut.match_must_be_total(step)  #197 (line in Coconut source)

else:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    @_coconut_match_params('3 func, go, step', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "go": '_coconut.typing.Callable[[T.Any], T.Any]', "step": 'ProgramViewT', "return": 'T.Any'})  #198 (line in Coconut source)
    def _interpret(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #197 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #197 (line in Coconut source)

        if TYPE_CHECKING:  #197 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #197 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
        if not _coconut_match_check_5:  #199 (line in Coconut source)
            if TYPE_CHECKING:  #199 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #199 (line in Coconut source)
                x = _coconut_sentinel  #199 (line in Coconut source)
            if _coconut_match_args_len == 3:  #199 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2]  #199 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Return):  #199 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_30, Return, 'Return', 1)  #199 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #199 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31[0]  #199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                            _coconut_match_check_5 = True  #199 (line in Coconut source)
            if _coconut_match_check_5:  #199 (line in Coconut source)
                x = _coconut_match_set_name_x  #199 (line in Coconut source)

                return _coconut_tail_call_of(pure)(x)  #199 (line in Coconut source)

        if not _coconut_match_check_5:  #200 (line in Coconut source)
            if TYPE_CHECKING:  #200 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #200 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #200 (line in Coconut source)
                _coconut_match_set_name_go = _coconut_sentinel  #200 (line in Coconut source)
                _coconut_match_set_name_instr = _coconut_sentinel  #200 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_sentinel  #200 (line in Coconut source)
                func = _coconut_sentinel  #200 (line in Coconut source)
                go = _coconut_sentinel  #200 (line in Coconut source)
                instr = _coconut_sentinel  #200 (line in Coconut source)
                cont = _coconut_sentinel  #200 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs) and ("go" not in _coconut_match_kwargs):  #200 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #200 (line in Coconut source)
                _coconut_match_set_name_go = _coconut_match_args[1]  #200 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2]  #200 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Then):  #200 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_match_temp_32, Then, 'Then', 2)  #200 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #200 (line in Coconut source)
                        _coconut_match_set_name_instr = _coconut_match_temp_33[0]  #200 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_33[1]  #200 (line in Coconut source)
                        if not _coconut_match_kwargs:  #200 (line in Coconut source)
                            _coconut_match_check_5 = True  #200 (line in Coconut source)
            if _coconut_match_check_5:  #200 (line in Coconut source)
                func = _coconut_match_set_name_func  #200 (line in Coconut source)
                go = _coconut_match_set_name_go  #200 (line in Coconut source)
                instr = _coconut_match_set_name_instr  #200 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #200 (line in Coconut source)

                return _coconut_tail_call_of((bind))(func(instr), (_coconut_base_compose(cont, (go, 0, False))))  #200 (line in Coconut source)



        if _coconut_match_check_5 is False:  #197 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _interpret:', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)




@_coconut_tco  #203 (line in Coconut source)
def liftProgram(m: T.Any) -> ProgramT:  #203 (line in Coconut source)
    """
    liftProgram :: Monad m => Program instr a -> ProgramT instr m a
    -- a program with any monad below it
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(mapInstr)(ident, _purely(_asProgram(m)))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftProgram)  #203 (line in Coconut source)


def _purely(m: ProgramT) -> ProgramT:  #211 (line in Coconut source)
    _coconut_case_match_to_1 = m.action  #212 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #213 (line in Coconut source)
    if TYPE_CHECKING:  #213 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #213 (line in Coconut source)
        _coconut_match_set_name_inner = _coconut_sentinel  #213 (line in Coconut source)
        _coconut_match_set_name_cont = _coconut_sentinel  #213 (line in Coconut source)
        inner = _coconut_sentinel  #213 (line in Coconut source)
        cont = _coconut_sentinel  #213 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Bind):  #213 (line in Coconut source)
        _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_1, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #213 (line in Coconut source)
        if _coconut_match_temp_34 is not None:  #213 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_match_temp_34[0]  #213 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_match_temp_34[1]  #213 (line in Coconut source)
            _coconut_case_match_check_1 = True  #213 (line in Coconut source)
    if _coconut_case_match_check_1:  #213 (line in Coconut source)
        inner = _coconut_match_set_name_inner  #213 (line in Coconut source)
        cont = _coconut_match_set_name_cont  #213 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #213 (line in Coconut source)
        return ProgramT(Bind(_purely(_asProgram(inner)), _coconut_base_compose(cont, (_asProgram, 0, False), (_purely, 0, False))))  #214 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #215 (line in Coconut source)
        if TYPE_CHECKING:  #215 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #215 (line in Coconut source)
        _coconut_case_match_check_1 = True  #215 (line in Coconut source)
        if _coconut_case_match_check_1:  #215 (line in Coconut source)
            _coconut_case_match_check_1 = False  #215 (line in Coconut source)
            if not _coconut_case_match_check_1:  #215 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Pure):  #215 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_1, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #215 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #215 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #215 (line in Coconut source)

            if not _coconut_case_match_check_1:  #215 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _Instr):  #215 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Instr and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Instr, '_Instr', 1)  #215 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #215 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #215 (line in Coconut source)


        if _coconut_case_match_check_1 is True:  #215 (line in Coconut source)
            return m  #216 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #217 (line in Coconut source)
        if TYPE_CHECKING:  #217 (line in Coconut source)
            action = _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #217 (line in Coconut source)
            try: assert not _coconut.isinstance(_coconut_case_match_to_1, (_coconut.unhandled_data_type(Bind, 2)[0] or Bind, _coconut.unhandled_data_type(Pure, 1)[0] or Pure, _Instr))  #217 (line in Coconut source)
            finally: pass  #217 (line in Coconut source)
        action = _coconut_case_match_to_1  #217 (line in Coconut source)
        return ProgramT(Pure(runIdentity((asActionOf)(action, Identity(None)))))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_purely)  #211 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def mapInstr(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ProgramT:  #221 (line in Coconut source)
    """
    mapInstr :: Monad m => (forall x. instr1 x -> instr2 x) -> ProgramT instr1 m a -> ProgramT instr2 m a
    -- a program with every instruction translated
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(_mapped)(func, _asProgram(m))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapInstr)  #221 (line in Coconut source)


def _mapped(func: _coconut.typing.Callable[[T.Any], T.Any], m: ProgramT) -> ProgramT:  #229 (line in Coconut source)
    _coconut_case_match_to_2 = m.action  #230 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #231 (line in Coconut source)
    if TYPE_CHECKING:  #231 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #231 (line in Coconut source)
        _coconut_match_set_name_inner = _coconut_sentinel  #231 (line in Coconut source)
        _coconut_match_set_name_cont = _coconut_sentinel  #231 (line in Coconut source)
        inner = _coconut_sentinel  #231 (line in Coconut source)
        cont = _coconut_sentinel  #231 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Bind):  #231 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_match_fields(_coconut_case_match_to_2, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #231 (line in Coconut source)
        if _coconut_match_temp_37 is not None:  #231 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_match_temp_37[0]  #231 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_match_temp_37[1]  #231 (line in Coconut source)
            _coconut_case_match_check_2 = True  #231 (line in Coconut source)
    if _coconut_case_match_check_2:  #231 (line in Coconut source)
        inner = _coconut_match_set_name_inner  #231 (line in Coconut source)
        cont = _coconut_match_set_name_cont  #231 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #231 (line in Coconut source)
        return ProgramT(Bind(_mapped(func, _asProgram(inner)), _coconut_base_compose(cont, (_asProgram, 0, False), (_coconut_partial(_mapped, func), 0, False))))  #232 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #233 (line in Coconut source)
        if TYPE_CHECKING:  #233 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #233 (line in Coconut source)
            _coconut_match_set_name_instr = _coconut_sentinel  #233 (line in Coconut source)
            instr = _coconut_sentinel  #233 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Instr):  #233 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Instr and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Instr, '_Instr', 1)  #233 (line in Coconut source)
            if _coconut_match_temp_38 is not None:  #233 (line in Coconut source)
                _coconut_match_set_name_instr = _coconut_match_temp_38[0]  #233 (line in Coconut source)
                _coconut_case_match_check_2 = True  #233 (line in Coconut source)
        if _coconut_case_match_check_2:  #233 (line in Coconut source)
            instr = _coconut_match_set_name_instr  #233 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #233 (line in Coconut source)
            return ProgramT(_Instr(func(instr)))  #234 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #235 (line in Coconut source)
        return m  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapped)  #229 (line in Coconut source)


__all__ = [  #239 (line in Coconut source)
    "ProgramT",  #240 (line in Coconut source)
    "Program",  #241 (line in Coconut source)
    "singleton",  #242 (line in Coconut source)
    "ProgramViewT",  #243 (line in Coconut source)
    "Return",  #244 (line in Coconut source)
    "Then",  #245 (line in Coconut source)
    "ProgramView",  #246 (line in Coconut source)
    "view",  #247 (line in Coconut source)
    "viewT",  #248 (line in Coconut source)
    "unviewT",  #249 (line in Coconut source)
    "interpretWithMonad",  #250 (line in Coconut source)
    "interpretWithMonadT",  #251 (line in Coconut source)
    "liftProgram",  #252 (line in Coconut source)
    "mapInstr"]  #253 (line in Coconut source)
