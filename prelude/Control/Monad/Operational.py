#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1c14aba

# Compiled with Coconut version 3.4.0-post_dev140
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #34 (line in Coconut source)
    import typing as T  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    try:  #34 (line in Coconut source)
        T = _coconut.typing  #34 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #34 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #34 (line in Coconut source)

from prelude.base.classes import Monadic  #36 (line in Coconut source)
from prelude.base.classes import Pure  #36 (line in Coconut source)
from prelude.base.classes import asActionOf  #36 (line in Coconut source)
from prelude.base.classes import bind  #36 (line in Coconut source)
from prelude.base.classes import liftIO  #36 (line in Coconut source)
from prelude.base.classes import pure  #36 (line in Coconut source)
from prelude.base.trampoline import Bind  #37 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #38 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #38 (line in Coconut source)


class _Instr(_coconut.NamedTuple("_Instr", [("instr", 'T.Any')])):  #41 (line in Coconut source)
    """An instruction, as what a ProgramT does."""  #42 (line in Coconut source)


    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('instr',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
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
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #57 (line in Coconut source)
if TYPE_CHECKING:  #45 (line in Coconut source)
    class _coconut_data_fields_ProgramT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #45 (line in Coconut source)
        __match_args__ = ('action',)  #45 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'ProgramT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def action(self) -> 'T.Any':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    class _coconut_data_fields_ProgramT(_coconut.NamedTuple("ProgramT", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #45 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        action: T.Any  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #45 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #45 (line in Coconut source)
        __iter_getitem__ = None  #45 (line in Coconut source)

    @staticmethod  #50 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> ProgramT[T.Any, T.Any, _coconut_typevar_B_0]:  #51 (line in Coconut source)
        return ProgramT(Pure(x))  #51 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __fmap__(self,  #53 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> ProgramT[_coconut_typevar_I_0, _coconut_typevar_M_0, _coconut_typevar_B_1]:  #54 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(  #53 (line in Coconut source)
            lambda a: ProgramT(Pure(func(a))))  #54 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], ProgramT[_coconut_typevar_I_0, _coconut_typevar_M_0, _coconut_typevar_B_2]]) -> ProgramT[_coconut_typevar_I_0, _coconut_typevar_M_0, _coconut_typevar_B_2]:  #57 (line in Coconut source)
        return ProgramT(Bind(self, func))  #60 (line in Coconut source)


    @staticmethod  #62 (line in Coconut source)
    def __lift__(m: T.Any) -> ProgramT:  #63 (line in Coconut source)
        return ProgramT(m)  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ProgramT:  #66 (line in Coconut source)
        return ProgramT(liftIO(io))  #66 (line in Coconut source)


    def __repr__(self) -> str:  #68 (line in Coconut source)
        return "<ProgramT>"  #68 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #68 (line in Coconut source)

_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #71 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #71 (line in Coconut source)
if TYPE_CHECKING:  #71 (line in Coconut source)
    Program = _coconut.TypeAliasType("Program", 'ProgramT[_coconut_typevar_I_1, Identity, _coconut_typevar_A_1]', type_params=(_coconut_typevar_I_1, _coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    Program = _coconut_type_alias('Program', 'ProgramT[_coconut_typevar_I_1, Identity, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_I_1, _coconut_typevar_A_1,))  #71 (line in Coconut source)



_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #74 (line in Coconut source)
_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #74 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #74 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_ProgramViewT: 'ProgramViewT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]'  #74 (line in Coconut source)
class _coconut_union_ProgramViewT(_coconut.union_base, Monadic[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]):  #74 (line in Coconut source)
    """
    data ProgramViewT instr m a where
        Return :: a -> ProgramViewT instr m a
        (:>>=) :: instr b -> (b -> ProgramT instr m a) -> ProgramViewT instr m a
    -- the first step of a program (Then is Haskell's :>>=)
    """  #80 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    if TYPE_CHECKING:  #74 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ProgramViewT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #74 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ProgramViewT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #74 (line in Coconut source)
    else:  #74 (line in Coconut source)
        _coconut_union_variants = ('Return', 'Then')  #74 (line in Coconut source)

    @staticmethod  #85 (line in Coconut source)
    def __pure__(x: T.Any) -> ProgramViewT:  #86 (line in Coconut source)
        return Return(x)  #86 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def __fmap__(self: _coconut.typing.Union[Return[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2], Then[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> ProgramViewT:  # pyright: ignore[reportGeneralTypeIssues]  #88 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(_coconut_base_compose(  #88 (line in Coconut source)
            func, (Return, 0, False)))  #89 (line in Coconut source)


    if TYPE_CHECKING:  #92 (line in Coconut source)
        @_coconut_tco  #92 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[Return[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2], Then[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> ProgramViewT:  # pyright: ignore[reportGeneralTypeIssues]  #92 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #92 (line in Coconut source)
                if _coconut.isinstance(self, Return) or _coconut.isinstance(self, Then):  #92 (line in Coconut source)
                    pass  #92 (line in Coconut source)
                else:  #92 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #92 (line in Coconut source)
            if _coconut.isinstance(self, Return):  #94 (line in Coconut source)
                _coconut_case_x_0 = self.x  #94 (line in Coconut source)
                return func(_coconut_case_x_0)  #94 (line in Coconut source)
            if _coconut.isinstance(self, Then):  #95 (line in Coconut source)
                instr = self.instr  #95 (line in Coconut source)
                cont = self.cont  #95 (line in Coconut source)
                return Then(  #95 (line in Coconut source)
                    instr, lambda x: cont(x).__bind__(_coconut_forward_compose(func, unviewT)))  #96 (line in Coconut source)


            raise _coconut.NotImplementedError  #92 (line in Coconut source)
    else:  #92 (line in Coconut source)
        @_coconut_tco  #92 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'ProgramViewT'}, classdict=_coconut.locals())  #92 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #92 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #92 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #92 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #92 (line in Coconut source)
            if not _coconut_match_check_0:  #94 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #94 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #94 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Return):  #94 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Return, 'Return', 1)  #94 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #94 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #94 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #94 (line in Coconut source)
                            if not _coconut_match_kwargs:  #94 (line in Coconut source)
                                _coconut_match_check_0 = True  #94 (line in Coconut source)
                if _coconut_match_check_0:  #94 (line in Coconut source)
                    x = _coconut_match_set_name_x  #94 (line in Coconut source)
                    func = _coconut_match_set_name_func  #94 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #94 (line in Coconut source)

            if not _coconut_match_check_0:  #95 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #95 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #95 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #95 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Then):  #95 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, Then, 'Then', 2)  #95 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #95 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #95 (line in Coconut source)
                            _coconut_match_set_name_instr = _coconut_match_temp_5[0]  #95 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_match_temp_5[1]  #95 (line in Coconut source)
                            if not _coconut_match_kwargs:  #95 (line in Coconut source)
                                _coconut_match_check_0 = True  #95 (line in Coconut source)
                if _coconut_match_check_0:  #95 (line in Coconut source)
                    instr = _coconut_match_set_name_instr  #95 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #95 (line in Coconut source)
                    func = _coconut_match_set_name_func  #95 (line in Coconut source)

                    return Then(  #95 (line in Coconut source)
                        instr, lambda x: cont(x).__bind__(_coconut_forward_compose(func, unviewT)))  #96 (line in Coconut source)



            if _coconut_match_check_0 is False:  #92 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__', _coconut_match_args, _coconut_match_kwargs)  #92 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #74 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ProgramViewT = _coconut.class_named(_coconut_py_str('ProgramViewT'))(_coconut_union_ProgramViewT)  #74 (line in Coconut source)
if TYPE_CHECKING:  #81 (line in Coconut source)
    class _coconut_data_fields_Return(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]):  #81 (line in Coconut source)
        __match_args__ = ('x',)  #81 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_2') -> 'Return[_coconut.typing.Any, _coconut.typing.Any, _coconut_typevar_A_2]':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_2':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    class _coconut_data_fields_Return(_coconut.NamedTuple("Return", [("x", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]):  #81 (line in Coconut source)
        __slots__ = ()  #81 (line in Coconut source)
class Return(_coconut_union_ProgramViewT[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2], _coconut_data_fields_Return[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2], _coconut.union_variant, Monadic[_coconut_typevar_A_2]):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('x',)  #81 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        x: _coconut_typevar_A_2  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #81 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #81 (line in Coconut source)
        __iter_getitem__ = None  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #81 (line in Coconut source)
if TYPE_CHECKING:  #82 (line in Coconut source)
    class _coconut_data_fields_Then(_coconut.typing.Tuple['_coconut_typevar_I_2', '_coconut.typing.Callable[[T.Any], ProgramT[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]):  #82 (line in Coconut source)
        __match_args__ = ('instr', 'cont')  #82 (line in Coconut source)
        def __new__(cls, instr: '_coconut_typevar_I_2', cont: '_coconut.typing.Callable[[T.Any], ProgramT[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]]'):  #82 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #82 (line in Coconut source)
        @_coconut.property  #82 (line in Coconut source)
        def instr(self) -> '_coconut_typevar_I_2':  #82 (line in Coconut source)
            raise _coconut.NotImplementedError()  #82 (line in Coconut source)
        @_coconut.property  #82 (line in Coconut source)
        def cont(self) -> '_coconut.typing.Callable[[T.Any], ProgramT[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]]':  #82 (line in Coconut source)
            raise _coconut.NotImplementedError()  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    class _coconut_data_fields_Then(_coconut.NamedTuple("Then", [("instr", '_coconut_typevar_I_2'), ("cont", '_coconut.typing.Callable[[T.Any], ProgramT[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]]')]), _coconut.typing.Generic[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]):  #82 (line in Coconut source)
        __slots__ = ()  #82 (line in Coconut source)
class Then(_coconut_union_ProgramViewT[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2], _coconut_data_fields_Then[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2], _coconut.union_variant, Monadic[_coconut_typevar_A_2]):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('instr', 'cont')  #82 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #82 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #82 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        instr: _coconut_typevar_I_2  #82 (line in Coconut source)
        cont: _coconut.typing.Callable[[T.Any], ProgramT[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]]  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instr, cont,) = _coconut.data_field_getters(2)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #82 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #82 (line in Coconut source)
        __iter_getitem__ = None  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instr', 'cont'))  #82 (line in Coconut source)

if TYPE_CHECKING:  #74 (line in Coconut source)
    ProgramViewT: _coconut.typing.TypeAlias = _coconut.typing.Union[Return[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2], Then[_coconut_typevar_I_2, _coconut_typevar_M_1, _coconut_typevar_A_2]]  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    _coconut_union_ProgramViewT.__union_variants__ = (Return, Then)  #74 (line in Coconut source)
    _coconut_union_ProgramViewT.__union__ = _coconut_union_ProgramViewT  #74 (line in Coconut source)
    ProgramViewT = _coconut_union_ProgramViewT  #74 (line in Coconut source)

_coconut_typevar_I_3 = _coconut.typing.TypeVar("_coconut_typevar_I_3", infer_variance=True)  #100 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #100 (line in Coconut source)
if TYPE_CHECKING:  #100 (line in Coconut source)
    ProgramView = _coconut.TypeAliasType("ProgramView", 'ProgramViewT[_coconut_typevar_I_3, Identity, _coconut_typevar_A_3]', type_params=(_coconut_typevar_I_3, _coconut_typevar_A_3,))  # type: _coconut.typing.TypeAlias  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    ProgramView = _coconut_type_alias('ProgramView', 'ProgramViewT[_coconut_typevar_I_3, Identity, _coconut_typevar_A_3]', _coconut.globals(), None, None, (_coconut_typevar_I_3, _coconut_typevar_A_3,))  #100 (line in Coconut source)


if TYPE_CHECKING:  #102 (line in Coconut source)
    _Stack = _coconut.TypeAliasType("_Stack", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #102 (line in Coconut source)



class _Lifted(_coconut.NamedTuple("_Lifted", [("action", 'T.Any'), ("conts", '_Stack')])):  #105 (line in Coconut source)
    """A program that has got to an action of the monad below it."""  #106 (line in Coconut source)


    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('action', 'conts')  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        action: T.Any  #105 (line in Coconut source)
        conts: _Stack  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action, conts,) = _coconut.data_field_getters(2)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action', 'conts'))  #105 (line in Coconut source)

class _Rest(_coconut.NamedTuple("_Rest", [("conts", '_Stack')])):  #109 (line in Coconut source)
    """The rest of a program, as a continuation."""  #110 (line in Coconut source)

    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('conts',)  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        conts: _Stack  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (conts,) = _coconut.data_field_getters(1)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)

    def __call__(self, x: T.Any) -> ProgramT:  #112 (line in Coconut source)
        return ProgramT(Bind(ProgramT(Pure(x)), self))  #112 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('conts',))  #112 (line in Coconut source)

_nullProgram: ProgramT = ProgramT(Pure(()))  #115 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _asProgram(m: T.Any) -> ProgramT:  #118 (line in Coconut source)
    if (_coconut.isinstance)(m, ProgramT):  #119 (line in Coconut source)
        return m  #119 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullProgram)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asProgram)  #118 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def _advance(m: ProgramT, conts: _Stack) -> _coconut.typing.Union[ProgramViewT, _Lifted]:  #123 (line in Coconut source)
    while True:  #123 (line in Coconut source)
        _coconut_case_match_to_0 = m.action  #124 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #125 (line in Coconut source)
        if TYPE_CHECKING:  #125 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #125 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #125 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #125 (line in Coconut source)
            inner = _coconut_sentinel  #125 (line in Coconut source)
            cont = _coconut_sentinel  #125 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Bind if TYPE_CHECKING or _coconut_type(Bind) is _coconut_type else _coconut_checkable(Bind)):  #125 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #125 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #125 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_6[0]  #125 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_6[1]  #125 (line in Coconut source)
                _coconut_case_match_check_0 = True  #125 (line in Coconut source)
        if _coconut_case_match_check_0:  #125 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #125 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #125 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #125 (line in Coconut source)
            try:  #126 (line in Coconut source)
                _coconut_tre_check_0 = _advance is _coconut_recursive_func_0  #126 (line in Coconut source)
            except _coconut.NameError:  #126 (line in Coconut source)
                _coconut_tre_check_0 = False  #126 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #126 (line in Coconut source)
                (m, conts,) = (_asProgram(inner), (cont, conts),)  #126 (line in Coconut source)
                continue  #126 (line in Coconut source)
            else:  #126 (line in Coconut source)
                return _coconut_tail_call_of(_advance)(_asProgram(inner), (cont, conts))  #126 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #127 (line in Coconut source)
            if TYPE_CHECKING:  #127 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #127 (line in Coconut source)
                _coconut_match_set_name_instr = _coconut_sentinel  #127 (line in Coconut source)
                instr = _coconut_sentinel  #127 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Instr):  #127 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Instr and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Instr, '_Instr', 1)  #127 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #127 (line in Coconut source)
                    _coconut_match_set_name_instr = _coconut_match_temp_7[0]  #127 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_case_match_check_0:  #127 (line in Coconut source)
                instr = _coconut_match_set_name_instr  #127 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #127 (line in Coconut source)
                return Then(instr, _Rest(conts))  #128 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #129 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #129 (line in Coconut source)
                x = _coconut_sentinel  #129 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #129 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #129 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8[0]  #129 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_case_match_check_0:  #129 (line in Coconut source)
                x = _coconut_match_set_name_x  #129 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #129 (line in Coconut source)
                return _coconut_tail_call_of(_apply)(x, conts)  #130 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                action = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #131 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0, (_coconut.unhandled_data_type(Bind, 2)[0] or Bind, _Instr, _coconut.unhandled_data_type(Pure, 1)[0] or Pure))  #131 (line in Coconut source)
            action = _coconut_case_match_to_0  #131 (line in Coconut source)
            return _Lifted(action, conts)  #132 (line in Coconut source)
        return None  #123 (line in Coconut source)

_coconut_recursive_func_0 = _advance  #123 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance)  #123 (line in Coconut source)


if TYPE_CHECKING:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def _apply(x: T.Any, conts: _Stack) -> _coconut.typing.Union[ProgramViewT, _Lifted]:  #135 (line in Coconut source)
        """The rest of the program, given x."""  #135 (line in Coconut source)

        _coconut_case_x_1 = x  #138 (line in Coconut source)
        if not conts:  #138 (line in Coconut source)
            return Return(_coconut_case_x_1)  #138 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((conts,)))  #139 (line in Coconut source)
        _coconut_case_item_0 = conts  #139 (line in Coconut source)
        if _coconut.bool():  #139 (line in Coconut source)
            _coconut_case_inner_0 = _coconut_case_rest_0 = _coconut_sentinel  #139 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #139 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #139 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #139 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _Rest)  #139 (line in Coconut source)
            _coconut_case_x_2 = x  #139 (line in Coconut source)
            if not _coconut_case_inner_0:  #139 (line in Coconut source)
                return _apply(_coconut_case_x_2, _coconut_case_rest_0)  #139 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((conts,)))  #140 (line in Coconut source)
        if _coconut.isinstance(conts, _coconut.abc.Sequence) and not _coconut.isinstance(conts, (_coconut.str, _coconut.bytes)) and _coconut.len(conts) == 2 and _coconut.bool():  #140 (line in Coconut source)
            _coconut_case_inner_1 = _coconut_case_rest_1 = _coconut_sentinel  #140 (line in Coconut source)
            _coconut_case_item_2 = conts[0]  # pyright: ignore[reportGeneralTypeIssues]  #140 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _Rest)  #140 (line in Coconut source)
            return _apply(x, (_coconut_case_inner_1[0], (_Rest(_coconut_case_inner_1[1]), _coconut_case_rest_1)))  #140 (line in Coconut source)
        _coconut_case_conts_0 = _coconut_sentinel  #141 (line in Coconut source)
        return _advance(_asProgram(_coconut_case_conts_0[0](x)), _coconut_case_conts_0[1])  #141 (line in Coconut source)


else:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    @_coconut_match_params('0 x, conts', {"x": 'T.Any', "conts": '_Stack', "return": '_coconut.typing.Union[ProgramViewT, _Lifted]'})  #135 (line in Coconut source)
    def _apply(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
        """The rest of the program, given x."""  #135 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #135 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #135 (line in Coconut source)
        while True:  #135 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #135 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #135 (line in Coconut source)
            if not _coconut_match_check_1:  #138 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("conts" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #138 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("conts")  #138 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #138 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_match_temp_10  #138 (line in Coconut source)
                    if not _coconut_match_kwargs:  #138 (line in Coconut source)
                        _coconut_match_check_1 = True  #138 (line in Coconut source)
                if _coconut_match_check_1:  #138 (line in Coconut source)
                    x = _coconut_match_set_name_x  #138 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #138 (line in Coconut source)
                    if not conts:  #138 (line in Coconut source)

                        return Return(x)  #138 (line in Coconut source)
                    else:  #138 (line in Coconut source)
                        _coconut_match_check_1 = False  #138 (line in Coconut source)

            if not _coconut_match_check_1:  #139 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #139 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #139 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #139 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2):  #139 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[0]  #139 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_11[1]  #139 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, _Rest):  #139 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _Rest and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, _Rest, '_Rest', 1)  #139 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #139 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_match_temp_13[0]  #139 (line in Coconut source)
                                if not _coconut_match_kwargs:  #139 (line in Coconut source)
                                    _coconut_match_check_1 = True  #139 (line in Coconut source)
                if _coconut_match_check_1:  #139 (line in Coconut source)
                    x = _coconut_match_set_name_x  #139 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #139 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #139 (line in Coconut source)
                    if not inner:  #139 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #139 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x, (_Rest(inner), rest) if not inner)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #139 (line in Coconut source)

                        try:  #139 (line in Coconut source)
                            _coconut_tre_check_0 = _apply is _coconut_recursive_func_1  #139 (line in Coconut source)
                        except _coconut.NameError:  #139 (line in Coconut source)
                            _coconut_tre_check_0 = False  #139 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #139 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x, rest)  #139 (line in Coconut source)
                            continue  #139 (line in Coconut source)
                        else:  #139 (line in Coconut source)
                            return _coconut_tail_call_of(_apply)(x, rest)  #139 (line in Coconut source)

                    else:  #139 (line in Coconut source)
                        _coconut_match_check_1 = False  #139 (line in Coconut source)

            if not _coconut_match_check_1:  #140 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #140 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #140 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #140 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 2):  #140 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14[0]  #140 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_14[1]  #140 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_15, _Rest):  #140 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is _Rest and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, _Rest, '_Rest', 1)  #140 (line in Coconut source)
                            if _coconut_match_temp_16 is not None:  #140 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_match_temp_16[0]  #140 (line in Coconut source)
                                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                                    _coconut_match_check_1 = True  #140 (line in Coconut source)
                if _coconut_match_check_1:  #140 (line in Coconut source)
                    x = _coconut_match_set_name_x  #140 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #140 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #140 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #140 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x, (_Rest(inner), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #140 (line in Coconut source)

                    try:  #140 (line in Coconut source)
                        _coconut_tre_check_0 = _apply is _coconut_recursive_func_1  #140 (line in Coconut source)
                    except _coconut.NameError:  #140 (line in Coconut source)
                        _coconut_tre_check_0 = False  #140 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #140 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x, (inner[0], (_Rest(inner[1]), rest)))  #140 (line in Coconut source)
                        continue  #140 (line in Coconut source)
                    else:  #140 (line in Coconut source)
                        return _coconut_tail_call_of(_apply)(x, (inner[0], (_Rest(inner[1]), rest)))  #140 (line in Coconut source)


            if not _coconut_match_check_1:  #141 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #141 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("conts" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #141 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("conts")  #141 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17  #141 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_match_temp_18  #141 (line in Coconut source)
                    if not _coconut_match_kwargs:  #141 (line in Coconut source)
                        _coconut_match_check_1 = True  #141 (line in Coconut source)
                if _coconut_match_check_1:  #141 (line in Coconut source)
                    x = _coconut_match_set_name_x  #141 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #141 (line in Coconut source)

                    return _coconut_tail_call_of(_advance)(_asProgram(conts[0](x)), conts[1])  #141 (line in Coconut source)



            if _coconut_match_check_1 is False:  #135 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _apply', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
            return None  #135 (line in Coconut source)

    _coconut_recursive_func_1 = _apply  #135 (line in Coconut source)



def singleton(instr: T.Any) -> ProgramT[T.Any, T.Any, T.Any]:  #144 (line in Coconut source)
    """
    singleton :: instr a -> ProgramT instr m a
    -- the program of one instruction
    """  #148 (line in Coconut source)
    return ProgramT(_Instr(instr))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #144 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def view(m: T.Any) -> ProgramView[T.Any, T.Any]:  #152 (line in Coconut source)
    """
    view :: Program instr a -> ProgramView instr a
    -- the program's first step
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(_through)(_advance(_asProgram(m), ()))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(view)  #152 (line in Coconut source)


if TYPE_CHECKING:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def _through(step: _coconut.typing.Union[ProgramViewT, _Lifted]) -> ProgramViewT:  #160 (line in Coconut source)
        """Does a Program's lifted actions, which are Identity's."""  #160 (line in Coconut source)

        if _coconut.isinstance(step, _Lifted):  #163 (line in Coconut source)
            action = step.action  #163 (line in Coconut source)
            conts = step.conts  #163 (line in Coconut source)
            return _through(  #163 (line in Coconut source)
                _apply(runIdentity((asActionOf)(action, Identity(None))), conts))  #164 (line in Coconut source)
        return step  #166 (line in Coconut source)


else:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    @_coconut_match_params('0 step', {"step": '_coconut.typing.Union[ProgramViewT, _Lifted]', "return": 'ProgramViewT'})  #160 (line in Coconut source)
    def _through(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)
        """Does a Program's lifted actions, which are Identity's."""  #160 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #160 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #160 (line in Coconut source)
        while True:  #160 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #160 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
            if not _coconut_match_check_2:  #163 (line in Coconut source)
                if _coconut_match_args_len == 1:  #163 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #163 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, _Lifted):  #163 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Lifted and _coconut.len(_coconut_match_temp_19) == 2 else _coconut_match_data_fields(_coconut_match_temp_19, _Lifted, '_Lifted', 2)  #163 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #163 (line in Coconut source)
                            _coconut_match_set_name_action = _coconut_match_temp_20[0]  #163 (line in Coconut source)
                            _coconut_match_set_name_conts = _coconut_match_temp_20[1]  #163 (line in Coconut source)
                            if not _coconut_match_kwargs:  #163 (line in Coconut source)
                                _coconut_match_check_2 = True  #163 (line in Coconut source)
                if _coconut_match_check_2:  #163 (line in Coconut source)
                    action = _coconut_match_set_name_action  #163 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #163 (line in Coconut source)

                    try:  #163 (line in Coconut source)
                        _coconut_tre_check_0 = _through is _coconut_recursive_func_2  #163 (line in Coconut source)
                    except _coconut.NameError:  #163 (line in Coconut source)
                        _coconut_tre_check_0 = False  #163 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #163 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(  #163 (line in Coconut source)
                            _apply(runIdentity((asActionOf)(action, Identity(None))), conts))  #164 (line in Coconut source)
                        continue  #163 (line in Coconut source)
                    else:  #163 (line in Coconut source)
                        return _coconut_tail_call_of(_through)(  #163 (line in Coconut source)
                            _apply(runIdentity((asActionOf)(action, Identity(None))), conts))  #164 (line in Coconut source)


            if not _coconut_match_check_2:  #166 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("step" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("step")  #166 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_21  #166 (line in Coconut source)
                    if not _coconut_match_kwargs:  #166 (line in Coconut source)
                        _coconut_match_check_2 = True  #166 (line in Coconut source)
                if _coconut_match_check_2:  #166 (line in Coconut source)
                    step = _coconut_match_set_name_step  #166 (line in Coconut source)

                    return step  #166 (line in Coconut source)



            if _coconut_match_check_2 is False:  #160 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _through', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)
            return None  #160 (line in Coconut source)

    _coconut_recursive_func_2 = _through  #160 (line in Coconut source)



@_coconut_tco  #169 (line in Coconut source)
def viewT(m: T.Any) -> T.Any:  #169 (line in Coconut source)
    """
    viewT :: Monad m => ProgramT instr m a -> m (ProgramViewT instr m a)
    -- does the actions before the program's first instruction
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(_viewed)(_advance(_asProgram(m), ()))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewT)  #169 (line in Coconut source)


if TYPE_CHECKING:  #177 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    def _viewed(step: _coconut.typing.Union[ProgramViewT, _Lifted]) -> T.Any:  #177 (line in Coconut source)

        if _coconut.isinstance(step, _Lifted):  #179 (line in Coconut source)
            action = step.action  #179 (line in Coconut source)
            conts = step.conts  #179 (line in Coconut source)
            return (bind)(action, (lambda x: _viewed(_apply(x, conts))))  #179 (line in Coconut source)
        return pure(step)  #180 (line in Coconut source)


else:  #177 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    @_coconut_match_params('0 step', {"step": '_coconut.typing.Union[ProgramViewT, _Lifted]', "return": 'T.Any'})  #177 (line in Coconut source)
    def _viewed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #177 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #177 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #177 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #177 (line in Coconut source)
        if not _coconut_match_check_3:  #179 (line in Coconut source)
            if _coconut_match_args_len == 1:  #179 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, _Lifted):  #179 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is _Lifted and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, _Lifted, '_Lifted', 2)  #179 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #179 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_23[0]  #179 (line in Coconut source)
                        _coconut_match_set_name_conts = _coconut_match_temp_23[1]  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_3 = True  #179 (line in Coconut source)
            if _coconut_match_check_3:  #179 (line in Coconut source)
                action = _coconut_match_set_name_action  #179 (line in Coconut source)
                conts = _coconut_match_set_name_conts  #179 (line in Coconut source)

                return _coconut_tail_call_of((bind))(action, (lambda x: _viewed(_apply(x, conts))))  #179 (line in Coconut source)

        if not _coconut_match_check_3:  #180 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("step" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("step")  #180 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_temp_24  #180 (line in Coconut source)
                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                    _coconut_match_check_3 = True  #180 (line in Coconut source)
            if _coconut_match_check_3:  #180 (line in Coconut source)
                step = _coconut_match_set_name_step  #180 (line in Coconut source)

                return _coconut_tail_call_of(pure)(step)  #180 (line in Coconut source)



        if _coconut_match_check_3 is False:  #177 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _viewed', _coconut_match_args, _coconut_match_kwargs)  #177 (line in Coconut source)




if TYPE_CHECKING:  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    def unviewT(step: T.Any) -> ProgramT:  #183 (line in Coconut source)
        """
    unviewT :: Monad m => ProgramViewT instr m a -> ProgramT instr m a
    -- the program that starts with a step
    """  #183 (line in Coconut source)

        if _coconut.isinstance(step, Return):  #189 (line in Coconut source)
            x = step.x  #189 (line in Coconut source)
            return ProgramT(Pure(x))  #189 (line in Coconut source)
        if _coconut.isinstance(step, Then):  #190 (line in Coconut source)
            instr = step.instr  #190 (line in Coconut source)
            cont = step.cont  #190 (line in Coconut source)
            return singleton(instr).__bind__(cont)  #190 (line in Coconut source)
        return unviewT((asActionOf)(step, Return(None)))  #191 (line in Coconut source)


else:  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    @_coconut_match_params('0 step', {"step": 'T.Any', "return": 'ProgramT'})  #183 (line in Coconut source)
    def unviewT(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #183 (line in Coconut source)
        """
    unviewT :: Monad m => ProgramViewT instr m a -> ProgramT instr m a
    -- the program that starts with a step
    """  #183 (line in Coconut source)
        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #183 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #183 (line in Coconut source)
        while True:  #183 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #183 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #183 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #183 (line in Coconut source)
            if not _coconut_match_check_4:  #189 (line in Coconut source)
                if _coconut_match_args_len == 1:  #189 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #189 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, Return):  #189 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_25, Return, 'Return', 1)  #189 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #189 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_26[0]  #189 (line in Coconut source)
                            if not _coconut_match_kwargs:  #189 (line in Coconut source)
                                _coconut_match_check_4 = True  #189 (line in Coconut source)
                if _coconut_match_check_4:  #189 (line in Coconut source)
                    x = _coconut_match_set_name_x  #189 (line in Coconut source)

                    return ProgramT(Pure(x))  #189 (line in Coconut source)

            if not _coconut_match_check_4:  #190 (line in Coconut source)
                if _coconut_match_args_len == 1:  #190 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #190 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, Then):  #190 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_27, Then, 'Then', 2)  #190 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #190 (line in Coconut source)
                            _coconut_match_set_name_instr = _coconut_match_temp_28[0]  #190 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_match_temp_28[1]  #190 (line in Coconut source)
                            if not _coconut_match_kwargs:  #190 (line in Coconut source)
                                _coconut_match_check_4 = True  #190 (line in Coconut source)
                if _coconut_match_check_4:  #190 (line in Coconut source)
                    instr = _coconut_match_set_name_instr  #190 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #190 (line in Coconut source)

                    return _coconut_tail_call_of(singleton(instr).__bind__)(cont)  #190 (line in Coconut source)

            if not _coconut_match_check_4:  #191 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("step" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("step")  #191 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_29  #191 (line in Coconut source)
                    if not _coconut_match_kwargs:  #191 (line in Coconut source)
                        _coconut_match_check_4 = True  #191 (line in Coconut source)
                if _coconut_match_check_4:  #191 (line in Coconut source)
                    step = _coconut_match_set_name_step  #191 (line in Coconut source)

                    try:  #191 (line in Coconut source)
                        _coconut_tre_check_0 = unviewT is _coconut_recursive_func_3  #191 (line in Coconut source)
                    except _coconut.NameError:  #191 (line in Coconut source)
                        _coconut_tre_check_0 = False  #191 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #191 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2((asActionOf)(step, Return(None)))  #191 (line in Coconut source)
                        continue  #191 (line in Coconut source)
                    else:  #191 (line in Coconut source)
                        return _coconut_tail_call_of(unviewT)((asActionOf)(step, Return(None)))  #191 (line in Coconut source)




            if _coconut_match_check_4 is False:  #183 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def unviewT', _coconut_match_args, _coconut_match_kwargs)  #183 (line in Coconut source)
            return None  #183 (line in Coconut source)

    _coconut_recursive_func_3 = unviewT  #183 (line in Coconut source)



@_coconut_tco  #194 (line in Coconut source)
def interpretWithMonad(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #194 (line in Coconut source)
    """
    interpretWithMonad :: Monad m => (forall a. instr a -> m a) -> Program instr b -> m b
    -- does each instruction as an action of a monad
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(_interpret)(func, _coconut_partial(interpretWithMonad, func), view(m))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretWithMonad)  #194 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def interpretWithMonadT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #202 (line in Coconut source)
    """
    interpretWithMonadT :: Monad m => (forall x. instr x -> m x) -> ProgramT instr m a -> m a
    -- does each instruction as an action of the monad below the program
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of((bind))(viewT(m), _coconut_partial(_interpret, func, _coconut_partial(interpretWithMonadT, func)))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretWithMonadT)  #202 (line in Coconut source)


if TYPE_CHECKING:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    def _interpret(func: _coconut.typing.Callable[[T.Any], T.Any], go: _coconut.typing.Callable[[T.Any], T.Any], step: ProgramViewT) -> T.Any:  #210 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #210 (line in Coconut source)
            if _coconut.isinstance(step, Return) or _coconut.isinstance(step, Then):  #210 (line in Coconut source)
                pass  #210 (line in Coconut source)
            else:  #210 (line in Coconut source)
                _coconut.match_must_be_total(step)  #210 (line in Coconut source)
        if _coconut.isinstance(step, Return):  #212 (line in Coconut source)
            x = step.x  #212 (line in Coconut source)
            return pure(x)  #212 (line in Coconut source)
        if _coconut.isinstance(step, Then):  #213 (line in Coconut source)
            instr = step.instr  #213 (line in Coconut source)
            cont = step.cont  #213 (line in Coconut source)
            return (bind)(func(instr), (_coconut_base_compose(cont, (go, 0, False))))  #213 (line in Coconut source)


        raise _coconut.NotImplementedError  #210 (line in Coconut source)
else:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    @_coconut_match_params('3 func, go, step', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "go": '_coconut.typing.Callable[[T.Any], T.Any]', "step": 'ProgramViewT', "return": 'T.Any'})  #210 (line in Coconut source)
    def _interpret(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #210 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #210 (line in Coconut source)
        if not _coconut_match_check_5:  #212 (line in Coconut source)
            if _coconut_match_args_len == 3:  #212 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2]  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Return):  #212 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_30, Return, 'Return', 1)  #212 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #212 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31[0]  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_5 = True  #212 (line in Coconut source)
            if _coconut_match_check_5:  #212 (line in Coconut source)
                x = _coconut_match_set_name_x  #212 (line in Coconut source)

                return _coconut_tail_call_of(pure)(x)  #212 (line in Coconut source)

        if not _coconut_match_check_5:  #213 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs) and ("go" not in _coconut_match_kwargs):  #213 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #213 (line in Coconut source)
                _coconut_match_set_name_go = _coconut_match_args[1]  #213 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Then):  #213 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_match_temp_32, Then, 'Then', 2)  #213 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #213 (line in Coconut source)
                        _coconut_match_set_name_instr = _coconut_match_temp_33[0]  #213 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_33[1]  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_5 = True  #213 (line in Coconut source)
            if _coconut_match_check_5:  #213 (line in Coconut source)
                func = _coconut_match_set_name_func  #213 (line in Coconut source)
                go = _coconut_match_set_name_go  #213 (line in Coconut source)
                instr = _coconut_match_set_name_instr  #213 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #213 (line in Coconut source)

                return _coconut_tail_call_of((bind))(func(instr), (_coconut_base_compose(cont, (go, 0, False))))  #213 (line in Coconut source)



        if _coconut_match_check_5 is False:  #210 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _interpret', _coconut_match_args, _coconut_match_kwargs)  #210 (line in Coconut source)




@_coconut_tco  #216 (line in Coconut source)
def liftProgram(m: T.Any) -> ProgramT:  #216 (line in Coconut source)
    """
    liftProgram :: Monad m => Program instr a -> ProgramT instr m a
    -- a program with any monad below it
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(mapInstr)(ident, _purely(_asProgram(m)))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftProgram)  #216 (line in Coconut source)


def _purely(m: ProgramT) -> ProgramT:  #224 (line in Coconut source)
    _coconut_case_match_to_1 = m.action  #225 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #226 (line in Coconut source)
    if TYPE_CHECKING:  #226 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #226 (line in Coconut source)
        _coconut_match_set_name_inner = _coconut_sentinel  #226 (line in Coconut source)
        _coconut_match_set_name_cont = _coconut_sentinel  #226 (line in Coconut source)
        inner = _coconut_sentinel  #226 (line in Coconut source)
        cont = _coconut_sentinel  #226 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Bind if TYPE_CHECKING or _coconut_type(Bind) is _coconut_type else _coconut_checkable(Bind)):  #226 (line in Coconut source)
        _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_1, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #226 (line in Coconut source)
        if _coconut_match_temp_34 is not None:  #226 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_match_temp_34[0]  #226 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_match_temp_34[1]  #226 (line in Coconut source)
            _coconut_case_match_check_1 = True  #226 (line in Coconut source)
    if _coconut_case_match_check_1:  #226 (line in Coconut source)
        inner = _coconut_match_set_name_inner  #226 (line in Coconut source)
        cont = _coconut_match_set_name_cont  #226 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #226 (line in Coconut source)
        return ProgramT(  #227 (line in Coconut source)
            Bind(_purely(_asProgram(inner)), _coconut_base_compose(cont, (_asProgram, 0, False), (_purely, 0, False))))  #228 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #230 (line in Coconut source)
        if TYPE_CHECKING:  #230 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #230 (line in Coconut source)
        _coconut_case_match_check_1 = True  #230 (line in Coconut source)
        if _coconut_case_match_check_1:  #230 (line in Coconut source)
            _coconut_case_match_check_1 = False  #230 (line in Coconut source)
            if not _coconut_case_match_check_1:  #230 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #230 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_1, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #230 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #230 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #230 (line in Coconut source)

            if not _coconut_case_match_check_1:  #230 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _Instr):  #230 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Instr and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Instr, '_Instr', 1)  #230 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #230 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #230 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #230 (line in Coconut source)
            return m  #231 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #232 (line in Coconut source)
        if TYPE_CHECKING:  #232 (line in Coconut source)
            action = _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #232 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_1, (_coconut.unhandled_data_type(Bind, 2)[0] or Bind, _coconut.unhandled_data_type(Pure, 1)[0] or Pure, _Instr))  #232 (line in Coconut source)
        action = _coconut_case_match_to_1  #232 (line in Coconut source)
        return ProgramT(Pure(runIdentity((asActionOf)(action, Identity(None)))))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_purely)  #224 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def mapInstr(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ProgramT:  #236 (line in Coconut source)
    """
    mapInstr :: Monad m => (forall x. instr1 x -> instr2 x) -> ProgramT instr1 m a -> ProgramT instr2 m a
    -- a program with every instruction translated
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(_mapped)(func, _asProgram(m))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapInstr)  #236 (line in Coconut source)


def _mapped(func: _coconut.typing.Callable[[T.Any], T.Any], m: ProgramT) -> ProgramT:  #244 (line in Coconut source)
    _coconut_case_match_to_2 = m.action  #245 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #246 (line in Coconut source)
    if TYPE_CHECKING:  #246 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #246 (line in Coconut source)
        _coconut_match_set_name_inner = _coconut_sentinel  #246 (line in Coconut source)
        _coconut_match_set_name_cont = _coconut_sentinel  #246 (line in Coconut source)
        inner = _coconut_sentinel  #246 (line in Coconut source)
        cont = _coconut_sentinel  #246 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Bind if TYPE_CHECKING or _coconut_type(Bind) is _coconut_type else _coconut_checkable(Bind)):  #246 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_match_fields(_coconut_case_match_to_2, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        if _coconut_match_temp_37 is not None:  #246 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_match_temp_37[0]  #246 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_match_temp_37[1]  #246 (line in Coconut source)
            _coconut_case_match_check_2 = True  #246 (line in Coconut source)
    if _coconut_case_match_check_2:  #246 (line in Coconut source)
        inner = _coconut_match_set_name_inner  #246 (line in Coconut source)
        cont = _coconut_match_set_name_cont  #246 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #246 (line in Coconut source)
        return ProgramT(  #247 (line in Coconut source)
            Bind(  #248 (line in Coconut source)
                _mapped(func, _asProgram(inner)),  #249 (line in Coconut source)
                _coconut_base_compose(cont, (_asProgram, 0, False), (_coconut_partial(_mapped, func), 0, False))))  #250 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #253 (line in Coconut source)
        if TYPE_CHECKING:  #253 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #253 (line in Coconut source)
            _coconut_match_set_name_instr = _coconut_sentinel  #253 (line in Coconut source)
            instr = _coconut_sentinel  #253 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Instr):  #253 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Instr and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Instr, '_Instr', 1)  #253 (line in Coconut source)
            if _coconut_match_temp_38 is not None:  #253 (line in Coconut source)
                _coconut_match_set_name_instr = _coconut_match_temp_38[0]  #253 (line in Coconut source)
                _coconut_case_match_check_2 = True  #253 (line in Coconut source)
        if _coconut_case_match_check_2:  #253 (line in Coconut source)
            instr = _coconut_match_set_name_instr  #253 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #253 (line in Coconut source)
            return ProgramT(_Instr(func(instr)))  #254 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #255 (line in Coconut source)
        return m  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapped)  #244 (line in Coconut source)


__all__ = [  #259 (line in Coconut source)
    "ProgramT",  #260 (line in Coconut source)
    "Program",  #261 (line in Coconut source)
    "singleton",  #262 (line in Coconut source)
    "ProgramViewT",  #263 (line in Coconut source)
    "Return",  #264 (line in Coconut source)
    "Then",  #265 (line in Coconut source)
    "ProgramView",  #266 (line in Coconut source)
    "view",  #267 (line in Coconut source)
    "viewT",  #268 (line in Coconut source)
    "unviewT",  #269 (line in Coconut source)
    "interpretWithMonad",  #270 (line in Coconut source)
    "interpretWithMonadT",  #271 (line in Coconut source)
    "liftProgram",  #272 (line in Coconut source)
    "mapInstr"]  #273 (line in Coconut source)
