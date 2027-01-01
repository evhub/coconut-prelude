#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa25382d5

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Control/Monad/State/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.State: the State monad.

State computations are run by a stack-safe trampoline, so long chains of
binds (e.g. mapM_ over a long list, or forever) run in constant stack space.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import Generalizable  #10 (line in Coconut source)
from prelude.base.classes import Monadic  #10 (line in Coconut source)
from prelude.base.classes import asActionOf  #10 (line in Coconut source)
from prelude.base.classes import bind  #10 (line in Coconut source)
from prelude.base.trampoline import Bind  #11 (line in Coconut source)
from prelude.base.trampoline import advance  #11 (line in Coconut source)
from prelude.base.trampoline import drive  #11 (line in Coconut source)
from prelude.base.trampoline import resumed  #11 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import _Knot  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  # NOQA (re-exported, as mtl does)  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  # NOQA (re-exported, as mtl does)  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.State import evalStateT  # NOQA (re-exported, as mtl does)  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.State import execStateT  # NOQA (re-exported, as mtl does)  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.State import mapStateT  # NOQA (re-exported, as mtl does)  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.State import withStateT  # NOQA (re-exported, as mtl does)  #13 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #16 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #16 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #28 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #31 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    class _coconut_data_fields_State(_coconut.typing.Tuple['_coconut.typing.Union[(_coconut.typing.Callable[[_coconut_typevar_S_0], (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_S_0])]), Bind]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_0]):  #16 (line in Coconut source)
        __match_args__ = ('action',)  #16 (line in Coconut source)
        def __new__(cls, action: '_coconut.typing.Union[(_coconut.typing.Callable[[_coconut_typevar_S_0], (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_S_0])]), Bind]'):  #16 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #16 (line in Coconut source)
        @_coconut.property  #16 (line in Coconut source)
        def action(self) -> '_coconut.typing.Union[(_coconut.typing.Callable[[_coconut_typevar_S_0], (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_S_0])]), Bind]':  #16 (line in Coconut source)
            raise _coconut.NotImplementedError()  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    class _coconut_data_fields_State(_coconut.NamedTuple("State", [("action", '_coconut.typing.Union[(_coconut.typing.Callable[[_coconut_typevar_S_0], (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_S_0])]), Bind]')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_0]):  #16 (line in Coconut source)
        __slots__ = ()  #16 (line in Coconut source)
class State(_coconut_data_fields_State[_coconut_typevar_S_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], Generalizable, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_0]):  #16 (line in Coconut source)
    """
    newtype State s a = State {runState :: s -> (a, s)}
    -- State(func) wraps a function from a state to a (result, new state)
    --  pair; run it with runState(m, initial_state)
    """  #21 (line in Coconut source)

    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('action',)  #16 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #16 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #16 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        action: _coconut.typing.Union[(_coconut.typing.Callable[[_coconut_typevar_S_0], (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_S_0])]), Bind]  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #16 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #16 (line in Coconut source)
        __iter_getitem__ = None  #16 (line in Coconut source)
    _primitive = "__state__"  #23 (line in Coconut source)

    @staticmethod  #25 (line in Coconut source)
    def __pure__(x: T.Any) -> State[T.Any, T.Any]:  #26 (line in Coconut source)
        return State(lambda s: (x, s))  #26 (line in Coconut source)


    @_coconut_tco  #28 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> State[_coconut_typevar_S_0, _coconut_typevar_B_0]:  #28 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda x: State(lambda s: (func(x), s)))  #29 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], State[_coconut_typevar_S_0, _coconut_typevar_B_1]]) -> State[_coconut_typevar_S_0, _coconut_typevar_B_1]:  #31 (line in Coconut source)
        return State(Bind(self, func))  #32 (line in Coconut source)


    @staticmethod  #34 (line in Coconut source)
    def __state__(func: T.Any) -> State:  #35 (line in Coconut source)
        return State(func)  #35 (line in Coconut source)


    @staticmethod  #37 (line in Coconut source)
    def __mfix__(func: _coconut.typing.Callable[[_coconut.typing.Callable[[], T.Any]], T.Any]) -> State:  #38 (line in Coconut source)
        def action(s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #39 (line in Coconut source)
            knot = _Knot()  #40 (line in Coconut source)
            result = runState(func(knot), s)  #41 (line in Coconut source)
            knot.tie(result[0])  #42 (line in Coconut source)
            return result  #43 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(action, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #39 (line in Coconut source)


        return State(action)  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def generalize(self) -> T.Any:  #47 (line in Coconut source)
        from prelude.Control.Monad.State.Class import state as any_state  #48 (line in Coconut source)
        return _coconut_tail_call_of((bind))(any_state(_coconut_partial(advance, self, _run_step)), resumed)  #49 (line in Coconut source)


    def __repr__(self) -> str:  #51 (line in Coconut source)
        return "<State>"  #51 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #51 (line in Coconut source)

_nullState: State = State(lambda s: (None, s))  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def asState(m: T.Any) -> State:  #57 (line in Coconut source)
    """
    asState :: State s a -> State s a
    -- resolves placeholders like pure(x) to State
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullState)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asState)  #57 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _run_step(func: T.Any, s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #65 (line in Coconut source)
    return _coconut_tail_call_of(func)(s)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_step)  #65 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #68 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #68 (line in Coconut source)

def state(func: _coconut.typing.Callable[[_coconut_typevar_S_1], (_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_S_1])]) -> State[_coconut_typevar_S_1, _coconut_typevar_A_1]:  #68 (line in Coconut source)
    """
    state :: (s -> (a, s)) -> State s a
    """  #71 (line in Coconut source)
    return State(func)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(state)  #68 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def runState(m: State[_coconut_typevar_S_2, _coconut_typevar_A_2], s: _coconut_typevar_S_2) -> (_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_S_2]):  #75 (line in Coconut source)
    """
    runState :: State s a -> s -> (a, s)
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(drive)(asState(m), _run_step, s, asState)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runState)  #75 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #82 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #82 (line in Coconut source)

def evalState(m: State[_coconut_typevar_S_3, _coconut_typevar_A_3], s: _coconut_typevar_S_3) -> _coconut_typevar_A_3:  #82 (line in Coconut source)
    """
    evalState :: State s a -> s -> a
    """  #85 (line in Coconut source)
    return runState(m, s)[0]  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalState)  #82 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #89 (line in Coconut source)

def execState(m: State[_coconut_typevar_S_4, T.Any], s: _coconut_typevar_S_4) -> _coconut_typevar_S_4:  #89 (line in Coconut source)
    """
    execState :: State s a -> s -> s
    """  #92 (line in Coconut source)
    return runState(m, s)[1]  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execState)  #89 (line in Coconut source)


_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #96 (line in Coconut source)

def withState(func: _coconut.typing.Callable[[_coconut_typevar_S_5], _coconut_typevar_S_5], m: State[_coconut_typevar_S_5, _coconut_typevar_A_4]) -> State[_coconut_typevar_S_5, _coconut_typevar_A_4]:  #96 (line in Coconut source)
    """
    withState :: (s -> s) -> State s a -> State s a
    -- runs m on the state after applying func to it
    """  #100 (line in Coconut source)
    return State(lambda s: runState(m, func(s)))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withState)  #96 (line in Coconut source)


_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #104 (line in Coconut source)

def mapState(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut_typevar_S_6])], (_coconut.typing.Tuple[_coconut_typevar_B_2, _coconut_typevar_S_6])], m: State[_coconut_typevar_S_6, _coconut_typevar_A_5]) -> State[_coconut_typevar_S_6, _coconut_typevar_B_2]:  #104 (line in Coconut source)
    """
    mapState :: ((a, s) -> (b, s)) -> State s a -> State s b
    """  #107 (line in Coconut source)
    return State(lambda s: func(runState(m, s)))  #108 (line in Coconut source)


#: get :: State s s
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapState)  #104 (line in Coconut source)


get: State[T.Any, T.Any] = State(lambda s: (s, s))  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)


_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #115 (line in Coconut source)

def put(s: _coconut_typevar_S_7) -> State[_coconut_typevar_S_7, Unit]:  #115 (line in Coconut source)
    """
    put :: s -> State s ()
    """  #118 (line in Coconut source)
    return State(lambda _: ((), s))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #115 (line in Coconut source)


_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #122 (line in Coconut source)

def modify(func: _coconut.typing.Callable[[_coconut_typevar_S_8], _coconut_typevar_S_8]) -> State[_coconut_typevar_S_8, Unit]:  #122 (line in Coconut source)
    """
    modify :: (s -> s) -> State s ()
    """  #125 (line in Coconut source)
    return State(lambda s: ((), func(s)))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #122 (line in Coconut source)


modify_ = modify  #129 (line in Coconut source)


_coconut_typevar_S_9 = _coconut.typing.TypeVar("_coconut_typevar_S_9", infer_variance=True)  #132 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #132 (line in Coconut source)

def gets(func: _coconut.typing.Callable[[_coconut_typevar_S_9], _coconut_typevar_A_6]) -> State[_coconut_typevar_S_9, _coconut_typevar_A_6]:  #132 (line in Coconut source)
    """
    gets :: (s -> a) -> State s a
    """  #135 (line in Coconut source)
    return State(lambda s: (func(s), s))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gets)  #132 (line in Coconut source)


__all__ = [  #139 (line in Coconut source)
    "State",  #140 (line in Coconut source)
    "asState",  #141 (line in Coconut source)
    "state",  #142 (line in Coconut source)
    "runState",  #143 (line in Coconut source)
    "evalState",  #144 (line in Coconut source)
    "execState",  #145 (line in Coconut source)
    "withState",  #146 (line in Coconut source)
    "mapState",  #147 (line in Coconut source)
    "get",  #148 (line in Coconut source)
    "put",  #149 (line in Coconut source)
    "modify",  #150 (line in Coconut source)
    "modify_",  #151 (line in Coconut source)
    "gets",  #152 (line in Coconut source)
    "StateT",  #153 (line in Coconut source)
    "runStateT",  #154 (line in Coconut source)
    "evalStateT",  #155 (line in Coconut source)
    "execStateT",  #156 (line in Coconut source)
    "mapStateT",  #157 (line in Coconut source)
    "withStateT"]  #158 (line in Coconut source)
