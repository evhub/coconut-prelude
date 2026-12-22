#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9ecaf29e

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../../../prelude-source/Control/Monad/Trans/State/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.State: the StateT monad transformer, which adds a
state to an inner monad.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import empty  #8 (line in Coconut source)
from prelude.base.classes import alt  #8 (line in Coconut source)
from prelude.base.classes import Pure  #8 (line in Coconut source)
from prelude.base.trampoline import Bind  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_callCC_reset  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_callCC  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_catch  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_listen  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_pass  #12 (line in Coconut source)


class StateT(_coconut.collections.namedtuple("StateT", ('action',)), Monadic[T.Any]):  #15 (line in Coconut source)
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
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)

    @staticmethod  #23 (line in Coconut source)
    def __pure__(x: T.Any) -> StateT:  #24 (line in Coconut source)
        return StateT(lambda s: pure((x, s)))  #24 (line in Coconut source)


    @_coconut_tco  #26 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> StateT:  #26 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda a: StateT(lambda s: pure((func(a), s))))  #27 (line in Coconut source)


    def __bind__(self, func: T.Any) -> StateT:  #29 (line in Coconut source)
        return StateT(Bind(self, func))  #29 (line in Coconut source)


    @staticmethod  #31 (line in Coconut source)
    def __fail__(msg: str) -> StateT:  #32 (line in Coconut source)
        from prelude.base.classes import fail  #33 (line in Coconut source)
        return StateT(lambda _: fail(msg))  #34 (line in Coconut source)


    @staticmethod  #36 (line in Coconut source)
    def __empty__() -> StateT:  #37 (line in Coconut source)
        return StateT(lambda _: empty)  #37 (line in Coconut source)


    def __alt__(self, other: StateT) -> StateT:  #39 (line in Coconut source)
        return StateT(lambda s: alt(runStateT(self, s), runStateT(other, s)))  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    def __lift__(m: T.Any) -> StateT:  #42 (line in Coconut source)
        return StateT(lambda s: fmap(lambda a: (a, s), m))  #42 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def __liftIO__(io: T.Any) -> StateT:  #45 (line in Coconut source)
        return _coconut_tail_call_of(StateT.__lift__)(liftIO(io))  #45 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    def __state__(func: T.Any) -> StateT:  #48 (line in Coconut source)
        return StateT(lambda s: pure(func(s)))  #48 (line in Coconut source)


    @staticmethod  #50 (line in Coconut source)
    def __controlT__(func: T.Any) -> StateT:  #51 (line in Coconut source)
        return StateT(lambda s: func(_coconut_complex_partial(runStateT, {1: s}, 2, ())))  #51 (line in Coconut source)


    @staticmethod  #53 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def __resultT__(state: (_coconut.typing.Tuple[T.Any, T.Any])) -> Maybe[T.Any]:  #54 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state[0])  #54 (line in Coconut source)


    def __repr__(self) -> str:  #56 (line in Coconut source)
        return "<StateT>"  #56 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #56 (line in Coconut source)

_nullStateT: StateT = StateT(lambda s: pure((None, s)))  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def asStateT(m: T.Any) -> StateT:  #62 (line in Coconut source)
    """
    asStateT :: StateT s m a -> StateT s m a
    -- resolves placeholders like pure(x) and lift(m) to StateT
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, _nullStateT)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asStateT)  #62 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def _run(m: StateT, s: T.Any, conts: T.Tuple[T.Any, ...]) -> T.Any:  #70 (line in Coconut source)
    while True:  #70 (line in Coconut source)
        _coconut_match_to_0 = m.action  #71 (line in Coconut source)
        _coconut_match_check_0 = False  #71 (line in Coconut source)
        _coconut_match_set_name_inner = _coconut_sentinel  #71 (line in Coconut source)
        _coconut_match_set_name_cont = _coconut_sentinel  #71 (line in Coconut source)
        if TYPE_CHECKING:  #71 (line in Coconut source)
            inner = _coconut_sentinel  #71 (line in Coconut source)
            cont = _coconut_sentinel  #71 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Bind):  #71 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Bind, 'Bind', 2)  #71 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #71 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #71 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_0[1]  #71 (line in Coconut source)
                _coconut_match_check_0 = True  #71 (line in Coconut source)
        if _coconut_match_check_0:  #71 (line in Coconut source)
            if _coconut_match_set_name_inner is not _coconut_sentinel:  #71 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #71 (line in Coconut source)
            if _coconut_match_set_name_cont is not _coconut_sentinel:  #71 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #71 (line in Coconut source)
        if _coconut_match_check_0:  #71 (line in Coconut source)
            try:  #72 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #72 (line in Coconut source)
            except _coconut.NameError:  #72 (line in Coconut source)
                _coconut_tre_check_0 = False  #72 (line in Coconut source)
            if _coconut_tre_check_0:  #72 (line in Coconut source)
                (m, s, conts,) = (asStateT(inner), s, (cont, conts),)  #72 (line in Coconut source)
                continue  #72 (line in Coconut source)
            else:  #72 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asStateT(inner), s, (cont, conts))  #72 (line in Coconut source)

        result = m.action(s)  #73 (line in Coconut source)
        if not conts:  #74 (line in Coconut source)
            return result  #75 (line in Coconut source)
        next_cont, rest = conts  #76 (line in Coconut source)
        _coconut_match_to_1 = result  #77 (line in Coconut source)
        _coconut_match_check_1 = False  #77 (line in Coconut source)
        _coconut_match_temp_1 = False  #77 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_sentinel  #77 (line in Coconut source)
        _coconut_match_set_name_new_s = _coconut_sentinel  #77 (line in Coconut source)
        if TYPE_CHECKING:  #77 (line in Coconut source)
            a = _coconut_sentinel  #77 (line in Coconut source)
            new_s = _coconut_sentinel  #77 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_1, Pure):  #77 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_to_1, Pure, 'Pure', 1)  #77 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #77 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_temp_2[0]  #77 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #77 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)  #77 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_3[0]  #77 (line in Coconut source)
                    _coconut_match_set_name_new_s = _coconut_match_temp_3[1]  #77 (line in Coconut source)
                    _coconut_match_check_1 = True  #77 (line in Coconut source)
        if _coconut_match_check_1:  #77 (line in Coconut source)
            if _coconut_match_set_name_a is not _coconut_sentinel:  #77 (line in Coconut source)
                a = _coconut_match_set_name_a  #77 (line in Coconut source)
            if _coconut_match_set_name_new_s is not _coconut_sentinel:  #77 (line in Coconut source)
                new_s = _coconut_match_set_name_new_s  #77 (line in Coconut source)
        if _coconut_match_check_1 and (_coconut_match_temp_1):  #77 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Pure((a, new_s)) in result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #77 (line in Coconut source)
        if _coconut_match_check_1:  #77 (line in Coconut source)
            try:  #78 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #78 (line in Coconut source)
            except _coconut.NameError:  #78 (line in Coconut source)
                _coconut_tre_check_0 = False  #78 (line in Coconut source)
            if _coconut_tre_check_0:  #78 (line in Coconut source)
                (m, s, conts,) = (asStateT(next_cont(a)), new_s, rest,)  #78 (line in Coconut source)
                continue  #78 (line in Coconut source)
            else:  #78 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asStateT(next_cont(a)), new_s, rest)  #78 (line in Coconut source)

        @_coconut_tco  #79 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #79 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)
            _coconut_match_check_2 = False  #79 (line in Coconut source)
            _coconut_match_temp_4 = False  #79 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #79 (line in Coconut source)
            _coconut_match_set_name_s2 = _coconut_sentinel  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                a = _coconut_sentinel  #79 (line in Coconut source)
                s2 = _coconut_sentinel  #79 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #79 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #79 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #79 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
            if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #79 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #79 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)  #79 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_5[0]  #79 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_match_temp_5[1]  #79 (line in Coconut source)
                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                        _coconut_match_check_2 = True  #79 (line in Coconut source)
            if _coconut_match_check_2:  #79 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #79 (line in Coconut source)
                    a = _coconut_match_set_name_a  #79 (line in Coconut source)
                if _coconut_match_set_name_s2 is not _coconut_sentinel:  #79 (line in Coconut source)
                    s2 = _coconut_match_set_name_s2  #79 (line in Coconut source)
            if _coconut_match_check_2 and (_coconut_match_temp_4):  #79 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return result `bind` (def ((a, s2)) => _run(asStateT(next_cont(a)), s2, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #79 (line in Coconut source)
            if _coconut_match_check_2 is False:  #79 (line in Coconut source)
                raise _coconut_FunctionMatchError('return result `bind` (def ((a, s2)) => _run(asStateT(next_cont(a)), s2, rest))', _coconut_match_args)  #79 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asStateT(next_cont(a)), s2, rest)  #79 (line in Coconut source)

        return _coconut_tail_call_of((bind))(result, (_coconut_lambda_0))  #79 (line in Coconut source)
        return None  #70 (line in Coconut source)


_coconut_recursive_func_0 = _run  #70 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #70 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def runStateT(m: T.Any, s: T.Any) -> T.Any:  #82 (line in Coconut source)
    """
    runStateT :: StateT s m a -> s -> m (a, s)
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asStateT(m), s, ())  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStateT)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def evalStateT(m: T.Any, s: T.Any) -> T.Any:  #89 (line in Coconut source)
    """
    evalStateT :: Monad m => StateT s m a -> s -> m a
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), runStateT(m, s))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalStateT)  #89 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def execStateT(m: T.Any, s: T.Any) -> T.Any:  #96 (line in Coconut source)
    """
    execStateT :: Monad m => StateT s m a -> s -> m s
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((1)), runStateT(m, s))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execStateT)  #96 (line in Coconut source)


def state(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> StateT:  #103 (line in Coconut source)
    """
    state :: Monad m => (s -> (a, s)) -> StateT s m a
    """  #106 (line in Coconut source)
    return StateT(lambda s: pure(func(s)))  #107 (line in Coconut source)


#: get :: Monad m => StateT s m s
if not TYPE_CHECKING: _coconut_lazy_annotate_def(state)  #103 (line in Coconut source)


get: StateT = StateT(lambda s: pure((s, s)))  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)


def put(s: T.Any) -> StateT:  #114 (line in Coconut source)
    """
    put :: Monad m => s -> StateT s m ()
    """  #117 (line in Coconut source)
    return StateT(lambda _: pure(((), s)))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #114 (line in Coconut source)


def modify(func: _coconut.typing.Callable[[T.Any], T.Any]) -> StateT:  #121 (line in Coconut source)
    """
    modify :: Monad m => (s -> s) -> StateT s m ()
    """  #124 (line in Coconut source)
    return StateT(lambda s: pure(((), func(s))))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #121 (line in Coconut source)


modify_ = modify  #128 (line in Coconut source)


def gets(func: _coconut.typing.Callable[[T.Any], T.Any]) -> StateT:  #131 (line in Coconut source)
    """
    gets :: Monad m => (s -> a) -> StateT s m a
    """  #134 (line in Coconut source)
    return StateT(lambda s: pure((func(s), s)))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gets)  #131 (line in Coconut source)


def mapStateT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> StateT:  #138 (line in Coconut source)
    """
    mapStateT :: (m (a, s) -> n (b, s)) -> StateT s m a -> StateT s n b
    """  #141 (line in Coconut source)
    return StateT(lambda s: func(runStateT(m, s)))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapStateT)  #138 (line in Coconut source)


def withStateT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> StateT:  #145 (line in Coconut source)
    """
    withStateT :: (s -> s) -> StateT s m a -> StateT s m a
    """  #148 (line in Coconut source)
    return StateT(lambda s: runStateT(m, func(s)))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withStateT)  #145 (line in Coconut source)


def modifyM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> StateT:  #152 (line in Coconut source)
    """
    modifyM :: Monad m => (s -> m s) -> StateT s m ()
    """  #155 (line in Coconut source)
    return StateT(lambda s: fmap(lambda new_s: ((), new_s), func(s)))  #156 (line in Coconut source)


# State s = StateT s Identity (Control.Monad.State has a faster State type):

if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyM)  #152 (line in Coconut source)


State = StateT  #161 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def runState(m: T.Any, s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #164 (line in Coconut source)
    """
    runState :: State s a -> s -> (a, s)
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(runStateT(m, s))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runState)  #164 (line in Coconut source)


def evalState(m: T.Any, s: T.Any) -> T.Any:  #171 (line in Coconut source)
    """
    evalState :: State s a -> s -> a
    """  #174 (line in Coconut source)
    return runState(m, s)[0]  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalState)  #171 (line in Coconut source)


def execState(m: T.Any, s: T.Any) -> T.Any:  #178 (line in Coconut source)
    """
    execState :: State s a -> s -> s
    """  #181 (line in Coconut source)
    return runState(m, s)[1]  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execState)  #178 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def mapState(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Any, T.Any])], (_coconut.typing.Tuple[T.Any, T.Any])], m: T.Any) -> StateT:  #185 (line in Coconut source)
    """
    mapState :: ((a, s) -> (b, s)) -> State s a -> State s b
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(mapStateT)(_coconut_base_compose(runIdentity, (func, 0, False), (pure, 0, False)), m)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapState)  #185 (line in Coconut source)


withState = withStateT  #192 (line in Coconut source)


# Lifting other operations (see Control.Monad.Signatures for their types):

#: liftCallCC :: CallCC m a' b' -> CallCC (StateT m) a b
#: -- where a' is what the inner monad returns for an a
#: --  (escaping goes back to the state that callCC was called in)
liftCallCC = _coconut_partial(_lift_callCC_reset, StateT)  #200 (line in Coconut source)

#: liftCallCC' :: CallCC m a' b' -> CallCC (StateT m) a b
#: -- like liftCallCC, but escaping keeps the current state
liftCallCC_ = _coconut_partial(_lift_callCC, StateT)  #204 (line in Coconut source)

#: liftCatch :: Catch e m a' -> Catch e (StateT m) a
liftCatch = _coconut_partial(_lift_catch, StateT)  #207 (line in Coconut source)

#: liftListen :: Monad m => Listen w m a' -> Listen w (StateT m) a
liftListen = _coconut_partial(_lift_listen, StateT)  #210 (line in Coconut source)

#: liftPass :: Monad m => Pass w m a' -> Pass w (StateT m) a
liftPass = _coconut_partial(_lift_pass, StateT)  #213 (line in Coconut source)


__all__ = ["StateT", "asStateT", "runStateT", "evalStateT", "execStateT", "state", "get", "put", "modify", "modify_", "gets", "mapStateT", "withStateT", "modifyM", "State", "runState", "evalState", "execState", "mapState", "withState", "liftCallCC", "liftCallCC_", "liftCatch", "liftListen", "liftPass"]  #216 (line in Coconut source)
