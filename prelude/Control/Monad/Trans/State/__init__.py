#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc0d9ebd0

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../../prelude-source/Control/Monad/Trans/State/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.State: the StateT monad transformer, which adds a
state to an inner monad.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.classes import asActionOf  #8 (line in Coconut source)
from prelude.base.classes import empty  #8 (line in Coconut source)
from prelude.base.classes import alt  #8 (line in Coconut source)
from prelude.base.classes import Pure  #8 (line in Coconut source)
from prelude.base.trampoline import Bind  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_callCC_reset  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_callCC  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_catch  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_listen  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_pass  #12 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #39 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    class _coconut_data_fields_StateT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #15 (line in Coconut source)
        __match_args__ = ('action',)  #15 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'StateT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #15 (line in Coconut source)
            raise _coconut.NotImplementedError()  #15 (line in Coconut source)
        @_coconut.property  #15 (line in Coconut source)
        def action(self) -> 'T.Any':  #15 (line in Coconut source)
            raise _coconut.NotImplementedError()  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    class _coconut_data_fields_StateT(_coconut.typing.NamedTuple("StateT", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #15 (line in Coconut source)
        __slots__ = ()  #15 (line in Coconut source)
class StateT(_coconut_data_fields_StateT[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #15 (line in Coconut source)
    """
    newtype StateT s m a = StateT {runStateT :: s -> m (a, s)}
    -- StateT(func) wraps a function from a state to an inner monadic
    --  (result, new state) pair; binds are run by a loop, so long chains
    --  of binds run in constant stack space when the inner monad is pure
    --  or stack-safe itself (like IO)
    """  #22 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ('action',)  #15 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #15 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #15 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        action: T.Any  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)

    @staticmethod  #23 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> StateT[T.Any, T.Any, _coconut_typevar_B_0]:  #24 (line in Coconut source)
        return StateT(lambda s: pure((x, s)))  #24 (line in Coconut source)


    @_coconut_tco  #26 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> StateT[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_B_1]:  #26 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda a: StateT(lambda s: pure((func(a), s))))  #27 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], StateT[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_B_2]]) -> StateT[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_B_2]:  #29 (line in Coconut source)
        return StateT(Bind(self, func))  #29 (line in Coconut source)


    @staticmethod  #31 (line in Coconut source)
    def __fail__(msg: str) -> StateT:  #32 (line in Coconut source)
        from prelude.base.classes import fail  #33 (line in Coconut source)
        return StateT(lambda _: fail(msg))  #34 (line in Coconut source)


    @staticmethod  #36 (line in Coconut source)
    def __empty__() -> StateT:  #37 (line in Coconut source)
        return StateT(lambda _: empty)  #37 (line in Coconut source)


    def __alt__(self, other: StateT[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_B_3]) -> StateT[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #39 (line in Coconut source)
        return StateT(  #39 (line in Coconut source)
            lambda s: alt(runStateT(self, s), runStateT(other, s)))  #40 (line in Coconut source)


    @staticmethod  #43 (line in Coconut source)
    def __lift__(m: T.Any) -> StateT:  #44 (line in Coconut source)
        return StateT(lambda s: fmap(lambda a: (a, s), m))  #44 (line in Coconut source)


    @staticmethod  #46 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    def __liftIO__(io: T.Any) -> StateT:  #47 (line in Coconut source)
        return _coconut_tail_call_of(StateT.__lift__)(liftIO(io))  #47 (line in Coconut source)


    @staticmethod  #49 (line in Coconut source)
    def __state__(func: T.Any) -> StateT:  #50 (line in Coconut source)
        return StateT(lambda s: pure(func(s)))  #50 (line in Coconut source)


    @staticmethod  #52 (line in Coconut source)
    def __controlT__(func: T.Any) -> StateT:  #53 (line in Coconut source)
        return StateT(lambda s: func(_coconut_complex_partial(runStateT, {1: s}, 2, ())))  #53 (line in Coconut source)


    @staticmethod  #55 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def __resultT__(state: (_coconut.typing.Tuple[T.Any, T.Any])) -> Maybe[T.Any]:  #56 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state[0])  #56 (line in Coconut source)


    def __repr__(self) -> str:  #58 (line in Coconut source)
        return "<StateT>"  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #58 (line in Coconut source)

_nullStateT: StateT = StateT(lambda s: pure((None, s)))  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def asStateT(m: T.Any) -> StateT:  #64 (line in Coconut source)
    """
    asStateT :: StateT s m a -> StateT s m a
    -- resolves placeholders like pure(x) and lift(m) to StateT
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullStateT)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asStateT)  #64 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def _run(m: StateT, s: T.Any, conts: T.Tuple[T.Any, ...]) -> T.Any:  #72 (line in Coconut source)
    while True:  #72 (line in Coconut source)
        _coconut_match_to_0 = m.action  #73 (line in Coconut source)
        _coconut_match_check_0 = False  #73 (line in Coconut source)
        if TYPE_CHECKING:  #73 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #73 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #73 (line in Coconut source)
            inner = _coconut_sentinel  #73 (line in Coconut source)
            cont = _coconut_sentinel  #73 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Bind):  #73 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #73 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #73 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #73 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_0[1]  #73 (line in Coconut source)
                _coconut_match_check_0 = True  #73 (line in Coconut source)
        if _coconut_match_check_0:  #73 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #73 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #73 (line in Coconut source)
        if _coconut_match_check_0:  #73 (line in Coconut source)
            try:  #74 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #74 (line in Coconut source)
            except _coconut.NameError:  #74 (line in Coconut source)
                _coconut_tre_check_0 = False  #74 (line in Coconut source)
            if _coconut_tre_check_0:  #74 (line in Coconut source)
                (m, s, conts,) = (asStateT(inner), s, (cont, conts),)  #74 (line in Coconut source)
                continue  #74 (line in Coconut source)
            else:  #74 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asStateT(inner), s, (cont, conts))  #74 (line in Coconut source)

        elif TYPE_CHECKING:  #74 (line in Coconut source)
            try: assert not _coconut.isinstance(m.action, _coconut.unhandled_data_type(Bind, 2)[0] or Bind)  #74 (line in Coconut source)
            finally: pass  #74 (line in Coconut source)
        result = m.action(s)  #75 (line in Coconut source)
        if not conts:  #76 (line in Coconut source)
            return result  #77 (line in Coconut source)
        next_cont, rest = conts  #78 (line in Coconut source)
        _coconut_match_to_1 = result  #79 (line in Coconut source)
        _coconut_match_check_1 = False  #79 (line in Coconut source)
        if TYPE_CHECKING:  #79 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #79 (line in Coconut source)
            _coconut_match_set_name_new_s = _coconut_sentinel  #79 (line in Coconut source)
            a = _coconut_sentinel  #79 (line in Coconut source)
            new_s = _coconut_sentinel  #79 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_1, Pure):  #79 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_to_1, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #79 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1[0]  #79 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #79 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_2[0]  #79 (line in Coconut source)
                    _coconut_match_set_name_new_s = _coconut_match_temp_2[1]  #79 (line in Coconut source)
                    _coconut_match_check_1 = True  #79 (line in Coconut source)
        if _coconut_match_check_1:  #79 (line in Coconut source)
            a = _coconut_match_set_name_a  #79 (line in Coconut source)
            new_s = _coconut_match_set_name_new_s  #79 (line in Coconut source)
        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #79 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Pure((a, new_s)) in result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #79 (line in Coconut source)
        if _coconut_match_check_1:  #79 (line in Coconut source)
            try:  #80 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #80 (line in Coconut source)
            except _coconut.NameError:  #80 (line in Coconut source)
                _coconut_tre_check_0 = False  #80 (line in Coconut source)
            if _coconut_tre_check_0:  #80 (line in Coconut source)
                (m, s, conts,) = (asStateT(next_cont(a)), new_s, rest,)  #80 (line in Coconut source)
                continue  #80 (line in Coconut source)
            else:  #80 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asStateT(next_cont(a)), new_s, rest)  #80 (line in Coconut source)

        @_coconut_tco  #81 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #81 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
            _coconut_match_check_2 = False  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #81 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut_sentinel  #81 (line in Coconut source)
                a = _coconut_sentinel  #81 (line in Coconut source)
                s2 = _coconut_sentinel  #81 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
            if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #81 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #81 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_3[0]  #81 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_match_temp_3[1]  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_2 = True  #81 (line in Coconut source)
            if _coconut_match_check_2:  #81 (line in Coconut source)
                a = _coconut_match_set_name_a  #81 (line in Coconut source)
                s2 = _coconut_match_set_name_s2  #81 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #81 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return result `bind` (def ((a, s2)) => _run(asStateT(next_cont(a)), s2, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #81 (line in Coconut source)
            if _coconut_match_check_2 is False:  #81 (line in Coconut source)
                raise _coconut_FunctionMatchError('return result `bind` (def ((a, s2)) => _run(asStateT(next_cont(a)), s2, rest))', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asStateT(next_cont(a)), s2, rest)  #81 (line in Coconut source)

        return _coconut_tail_call_of((bind))(result, (_coconut_lambda_0))  #81 (line in Coconut source)
        return None  #72 (line in Coconut source)


_coconut_recursive_func_0 = _run  #72 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #72 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def runStateT(m: T.Any, s: T.Any) -> T.Any:  #84 (line in Coconut source)
    """
    runStateT :: StateT s m a -> s -> m (a, s)
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asStateT(m), s, ())  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStateT)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def evalStateT(m: T.Any, s: T.Any) -> T.Any:  #91 (line in Coconut source)
    """
    evalStateT :: Monad m => StateT s m a -> s -> m a
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), runStateT(m, s))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalStateT)  #91 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def execStateT(m: T.Any, s: T.Any) -> T.Any:  #98 (line in Coconut source)
    """
    execStateT :: Monad m => StateT s m a -> s -> m s
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((1)), runStateT(m, s))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execStateT)  #98 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #105 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #105 (line in Coconut source)

def state(func: _coconut.typing.Callable[[_coconut_typevar_S_1], (_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_S_1])]) -> StateT[_coconut_typevar_S_1, T.Any, _coconut_typevar_A_1]:  #105 (line in Coconut source)
    """
    state :: Monad m => (s -> (a, s)) -> StateT s m a
    """  #108 (line in Coconut source)
    return StateT(lambda s: pure(func(s)))  #109 (line in Coconut source)


#: get :: Monad m => StateT s m s
if not TYPE_CHECKING: _coconut_lazy_annotate_def(state)  #105 (line in Coconut source)


get: StateT = StateT(lambda s: pure((s, s)))  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #116 (line in Coconut source)

def put(s: _coconut_typevar_S_2) -> StateT[_coconut_typevar_S_2, T.Any, Unit]:  #116 (line in Coconut source)
    """
    put :: Monad m => s -> StateT s m ()
    """  #119 (line in Coconut source)
    return StateT(lambda _: pure(((), s)))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #116 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #123 (line in Coconut source)

def modify(func: _coconut.typing.Callable[[_coconut_typevar_S_3], _coconut_typevar_S_3]) -> StateT[_coconut_typevar_S_3, T.Any, Unit]:  #123 (line in Coconut source)
    """
    modify :: Monad m => (s -> s) -> StateT s m ()
    """  #126 (line in Coconut source)
    return StateT(lambda s: pure(((), func(s))))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #123 (line in Coconut source)


modify_ = modify  #130 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #133 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #133 (line in Coconut source)

def gets(func: _coconut.typing.Callable[[_coconut_typevar_S_4], _coconut_typevar_A_2]) -> StateT[_coconut_typevar_S_4, T.Any, _coconut_typevar_A_2]:  #133 (line in Coconut source)
    """
    gets :: Monad m => (s -> a) -> StateT s m a
    """  #136 (line in Coconut source)
    return StateT(lambda s: pure((func(s), s)))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gets)  #133 (line in Coconut source)


def mapStateT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> StateT:  #140 (line in Coconut source)
    """
    mapStateT :: (m (a, s) -> n (b, s)) -> StateT s m a -> StateT s n b
    """  #143 (line in Coconut source)
    return StateT(lambda s: func(runStateT(m, s)))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapStateT)  #140 (line in Coconut source)


def withStateT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> StateT:  #147 (line in Coconut source)
    """
    withStateT :: (s -> s) -> StateT s m a -> StateT s m a
    """  #150 (line in Coconut source)
    return StateT(lambda s: runStateT(m, func(s)))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withStateT)  #147 (line in Coconut source)


def modifyM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> StateT:  #154 (line in Coconut source)
    """
    modifyM :: Monad m => (s -> m s) -> StateT s m ()
    """  #157 (line in Coconut source)
    return StateT(lambda s: fmap(lambda new_s: ((), new_s), func(s)))  #158 (line in Coconut source)


# State s = StateT s Identity (Control.Monad.State has a faster State type):

if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyM)  #154 (line in Coconut source)


State = StateT  #163 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def runState(m: T.Any, s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #166 (line in Coconut source)
    """
    runState :: State s a -> s -> (a, s)
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(runStateT(m, s))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runState)  #166 (line in Coconut source)


def evalState(m: T.Any, s: T.Any) -> T.Any:  #173 (line in Coconut source)
    """
    evalState :: State s a -> s -> a
    """  #176 (line in Coconut source)
    return runState(m, s)[0]  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalState)  #173 (line in Coconut source)


def execState(m: T.Any, s: T.Any) -> T.Any:  #180 (line in Coconut source)
    """
    execState :: State s a -> s -> s
    """  #183 (line in Coconut source)
    return runState(m, s)[1]  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execState)  #180 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def mapState(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Any, T.Any])], (_coconut.typing.Tuple[T.Any, T.Any])], m: T.Any) -> StateT:  #187 (line in Coconut source)
    """
    mapState :: ((a, s) -> (b, s)) -> State s a -> State s b
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(mapStateT)(_coconut_base_compose(runIdentity, (func, 0, False), (pure, 0, False)), m)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapState)  #187 (line in Coconut source)


withState = withStateT  #194 (line in Coconut source)


# Lifting other operations (see Control.Monad.Signatures for their types):

#: liftCallCC :: CallCC m a' b' -> CallCC (StateT m) a b
#: -- where a' is what the inner monad returns for an a
#: --  (escaping goes back to the state that callCC was called in)
liftCallCC = _coconut_partial(_lift_callCC_reset, StateT)  #202 (line in Coconut source)

#: liftCallCC' :: CallCC m a' b' -> CallCC (StateT m) a b
#: -- like liftCallCC, but escaping keeps the current state
liftCallCC_ = _coconut_partial(_lift_callCC, StateT)  #206 (line in Coconut source)

#: liftCatch :: Catch e m a' -> Catch e (StateT m) a
liftCatch = _coconut_partial(_lift_catch, StateT)  #209 (line in Coconut source)

#: liftListen :: Monad m => Listen w m a' -> Listen w (StateT m) a
liftListen = _coconut_partial(_lift_listen, StateT)  #212 (line in Coconut source)

#: liftPass :: Monad m => Pass w m a' -> Pass w (StateT m) a
liftPass = _coconut_partial(_lift_pass, StateT)  #215 (line in Coconut source)


__all__ = [  #218 (line in Coconut source)
    "StateT",  #219 (line in Coconut source)
    "asStateT",  #220 (line in Coconut source)
    "runStateT",  #221 (line in Coconut source)
    "evalStateT",  #222 (line in Coconut source)
    "execStateT",  #223 (line in Coconut source)
    "state",  #224 (line in Coconut source)
    "get",  #225 (line in Coconut source)
    "put",  #226 (line in Coconut source)
    "modify",  #227 (line in Coconut source)
    "modify_",  #228 (line in Coconut source)
    "gets",  #229 (line in Coconut source)
    "mapStateT",  #230 (line in Coconut source)
    "withStateT",  #231 (line in Coconut source)
    "modifyM",  #232 (line in Coconut source)
    "State",  #233 (line in Coconut source)
    "runState",  #234 (line in Coconut source)
    "evalState",  #235 (line in Coconut source)
    "execState",  #236 (line in Coconut source)
    "mapState",  #237 (line in Coconut source)
    "withState",  #238 (line in Coconut source)
    "liftCallCC",  #239 (line in Coconut source)
    "liftCallCC_",  #240 (line in Coconut source)
    "liftCatch",  #241 (line in Coconut source)
    "liftListen",  #242 (line in Coconut source)
    "liftPass"]  #243 (line in Coconut source)
