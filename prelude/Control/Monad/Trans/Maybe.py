#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4d6775c

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Control/Monad/Trans/Maybe.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Maybe: the MaybeT monad transformer, which adds
failure (Nothing) to an inner monad.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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

from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import asActionOf  #9 (line in Coconut source)
from prelude.base.classes import Pure  #9 (line in Coconut source)
from prelude.base.trampoline import Bind  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_callCC  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_catch  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_listen  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_pass  #11 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #14 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #14 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    class _coconut_data_fields_MaybeT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #14 (line in Coconut source)
        __match_args__ = ('action',)  #14 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'MaybeT[_coconut.typing.Any, _coconut.typing.Any]':  #14 (line in Coconut source)
            raise _coconut.NotImplementedError()  #14 (line in Coconut source)
        @_coconut.property  #14 (line in Coconut source)
        def action(self) -> 'T.Any':  #14 (line in Coconut source)
            raise _coconut.NotImplementedError()  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    class _coconut_data_fields_MaybeT(_coconut.typing.NamedTuple("MaybeT", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #14 (line in Coconut source)
        __slots__ = ()  #14 (line in Coconut source)
class MaybeT(_coconut_data_fields_MaybeT[_coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #14 (line in Coconut source)
    """
    newtype MaybeT m a = MaybeT {runMaybeT :: m (Maybe a)}
    -- MaybeT(m) wraps an inner monadic Maybe; binds are run by a loop, so
    --  long chains of binds run in constant stack space when the inner
    --  monad is pure or stack-safe itself
    """  #20 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ('action',)  #14 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #14 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #14 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        action: T.Any  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)

    @staticmethod  #21 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> MaybeT[T.Any, _coconut_typevar_B_0]:  #22 (line in Coconut source)
        return MaybeT(pure(Just(x)))  #22 (line in Coconut source)


    @_coconut_tco  #24 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> MaybeT[_coconut_typevar_M_0, _coconut_typevar_B_1]:  #24 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda a: MaybeT(pure(Just(func(a)))))  #24 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], MaybeT[_coconut_typevar_M_0, _coconut_typevar_B_2]]) -> MaybeT[_coconut_typevar_M_0, _coconut_typevar_B_2]:  #26 (line in Coconut source)
        return MaybeT(Bind(self, func))  #26 (line in Coconut source)


    @staticmethod  #28 (line in Coconut source)
    def __fail__(msg: str) -> MaybeT:  #29 (line in Coconut source)
        return MaybeT(pure(nothing))  #29 (line in Coconut source)


    @staticmethod  #31 (line in Coconut source)
    def __empty__() -> MaybeT:  #32 (line in Coconut source)
        return MaybeT(pure(nothing))  #32 (line in Coconut source)


    def __alt__(self, other: MaybeT[_coconut_typevar_M_0, _coconut_typevar_B_3]) -> MaybeT[_coconut_typevar_M_0, _coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #34 (line in Coconut source)
        return MaybeT((bind)(runMaybeT(self), (lambda ma: pure(ma) if (isinstance)(ma, Just) else runMaybeT(other))))  #35 (line in Coconut source)


    @staticmethod  #37 (line in Coconut source)
    def __lift__(m: T.Any) -> MaybeT:  #38 (line in Coconut source)
        return MaybeT(fmap(Just, m))  #38 (line in Coconut source)


    @staticmethod  #40 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    def __liftIO__(io: T.Any) -> MaybeT:  #41 (line in Coconut source)
        return _coconut_tail_call_of(MaybeT.__lift__)(liftIO(io))  #41 (line in Coconut source)


    @staticmethod  #43 (line in Coconut source)
    def __controlT__(func: T.Any) -> MaybeT:  #44 (line in Coconut source)
        return MaybeT(func(runMaybeT))  #44 (line in Coconut source)


    @staticmethod  #46 (line in Coconut source)
    def __resultT__(state: Maybe[T.Any]) -> Maybe[T.Any]:  #47 (line in Coconut source)
        return state  #47 (line in Coconut source)


    def __repr__(self) -> str:  #49 (line in Coconut source)
        return "<MaybeT>"  #49 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #49 (line in Coconut source)

_nullMaybeT: MaybeT = MaybeT(pure(nothing))  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def asMaybeT(m: T.Any) -> MaybeT:  #55 (line in Coconut source)
    """
    asMaybeT :: MaybeT m a -> MaybeT m a
    -- resolves placeholders like pure(x) and lift(m) to MaybeT
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullMaybeT)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asMaybeT)  #55 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def _continue(ma: Maybe[T.Any], next_cont: T.Any, rest: T.Tuple[T.Any, ...]) -> T.Any:  #63 (line in Coconut source)
    if (isinstance)(ma, Just):  #64 (line in Coconut source)
        return _coconut_tail_call_of(_run)(asMaybeT(next_cont(ma.x)), rest)  #64 (line in Coconut source)
    return _coconut_tail_call_of(pure)(nothing)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_continue)  #63 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _run(m: MaybeT, conts: T.Tuple[T.Any, ...]) -> T.Any:  #67 (line in Coconut source)
    while True:  #67 (line in Coconut source)
        _coconut_match_to_0 = m.action  #68 (line in Coconut source)
        _coconut_match_check_0 = False  #68 (line in Coconut source)
        if TYPE_CHECKING:  #68 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #68 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #68 (line in Coconut source)
            inner = _coconut_sentinel  #68 (line in Coconut source)
            cont = _coconut_sentinel  #68 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Bind):  #68 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #68 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #68 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #68 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_0[1]  #68 (line in Coconut source)
                _coconut_match_check_0 = True  #68 (line in Coconut source)
        if _coconut_match_check_0:  #68 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #68 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #68 (line in Coconut source)
        if _coconut_match_check_0:  #68 (line in Coconut source)
            try:  #69 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #69 (line in Coconut source)
            except _coconut.NameError:  #69 (line in Coconut source)
                _coconut_tre_check_0 = False  #69 (line in Coconut source)
            if _coconut_tre_check_0:  #69 (line in Coconut source)
                (m, conts,) = (asMaybeT(inner), (cont, conts),)  #69 (line in Coconut source)
                continue  #69 (line in Coconut source)
            else:  #69 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asMaybeT(inner), (cont, conts))  #69 (line in Coconut source)

        elif TYPE_CHECKING:  #69 (line in Coconut source)
            try: assert not _coconut.isinstance(m.action, _coconut.unhandled_data_type(Bind, 2)[0] or Bind)  #69 (line in Coconut source)
            finally: pass  #69 (line in Coconut source)
        result = m.action  #70 (line in Coconut source)
        if not conts:  #71 (line in Coconut source)
            return result  #72 (line in Coconut source)
        next_cont, rest = conts  #73 (line in Coconut source)
        _coconut_match_to_1 = result  #74 (line in Coconut source)
        _coconut_match_check_1 = False  #74 (line in Coconut source)
        if TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #74 (line in Coconut source)
            a = _coconut_sentinel  #74 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_1, Pure):  #74 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_to_1, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #74 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #74 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1[0]  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Just):  #74 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #74 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #74 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_3[0]  #74 (line in Coconut source)
                        _coconut_match_check_1 = True  #74 (line in Coconut source)
        if _coconut_match_check_1:  #74 (line in Coconut source)
            a = _coconut_match_set_name_a  #74 (line in Coconut source)
        if _coconut_match_check_1:  #74 (line in Coconut source)
            try:  #75 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #75 (line in Coconut source)
            except _coconut.NameError:  #75 (line in Coconut source)
                _coconut_tre_check_0 = False  #75 (line in Coconut source)
            if _coconut_tre_check_0:  #75 (line in Coconut source)
                (m, conts,) = (asMaybeT(next_cont(a)), rest,)  #75 (line in Coconut source)
                continue  #75 (line in Coconut source)
            else:  #75 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asMaybeT(next_cont(a)), rest)  #75 (line in Coconut source)

        return _coconut_tail_call_of((bind))(result, (lambda ma: _continue(ma, next_cont, rest)))  #76 (line in Coconut source)
        return None  #67 (line in Coconut source)


_coconut_recursive_func_0 = _run  #67 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #67 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def runMaybeT(m: T.Any) -> T.Any:  #79 (line in Coconut source)
    """
    runMaybeT :: MaybeT m a -> m (Maybe a)
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asMaybeT(m), ())  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runMaybeT)  #79 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #86 (line in Coconut source)

def hoistMaybe(m: Maybe[_coconut_typevar_A_1]) -> MaybeT[T.Any, _coconut_typevar_A_1]:  #86 (line in Coconut source)
    """
    hoistMaybe :: Applicative m => Maybe b -> MaybeT m b
    """  #89 (line in Coconut source)
    return MaybeT(pure(m))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistMaybe)  #86 (line in Coconut source)


def mapMaybeT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> MaybeT:  #93 (line in Coconut source)
    """
    mapMaybeT :: (m (Maybe a) -> n (Maybe b)) -> MaybeT m a -> MaybeT n b
    """  #96 (line in Coconut source)
    return MaybeT(func(runMaybeT(m)))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybeT)  #93 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def maybeToExceptT(err: T.Any, m: T.Any) -> T.Any:  #100 (line in Coconut source)
    """
    maybeToExceptT :: Functor m => e -> MaybeT m a -> ExceptT e m a
    """  #103 (line in Coconut source)
    from prelude.Control.Monad.Trans.Except import ExceptT  #104 (line in Coconut source)
    return _coconut_tail_call_of(ExceptT)(fmap(lambda ma: Right(ma.x) if (isinstance)(ma, Just) else Left(err), runMaybeT(m)))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeToExceptT)  #100 (line in Coconut source)


def exceptToMaybeT(m: T.Any) -> MaybeT:  #108 (line in Coconut source)
    """
    exceptToMaybeT :: Functor m => ExceptT e m a -> MaybeT m a
    """  #111 (line in Coconut source)
    from prelude.Control.Monad.Trans.Except import runExceptT  #112 (line in Coconut source)
    return MaybeT(fmap(lambda ea: Just(ea.x) if (isinstance)(ea, Right) else nothing, runExceptT(m)))  #113 (line in Coconut source)


# Lifting other operations (see Control.Monad.Signatures for their types):

#: liftCallCC :: CallCC m a' b' -> CallCC (MaybeT m) a b
#: -- where a' is what the inner monad returns for an a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(exceptToMaybeT)  #108 (line in Coconut source)


liftCallCC = _coconut_partial(_lift_callCC, MaybeT)  #120 (line in Coconut source)

#: liftCatch :: Catch e m a' -> Catch e (MaybeT m) a
liftCatch = _coconut_partial(_lift_catch, MaybeT)  #123 (line in Coconut source)

#: liftListen :: Monad m => Listen w m a' -> Listen w (MaybeT m) a
liftListen = _coconut_partial(_lift_listen, MaybeT)  #126 (line in Coconut source)

#: liftPass :: Monad m => Pass w m a' -> Pass w (MaybeT m) a
liftPass = _coconut_partial(_lift_pass, MaybeT)  #129 (line in Coconut source)


__all__ = [  #132 (line in Coconut source)
    "MaybeT",  #133 (line in Coconut source)
    "asMaybeT",  #134 (line in Coconut source)
    "runMaybeT",  #135 (line in Coconut source)
    "hoistMaybe",  #136 (line in Coconut source)
    "mapMaybeT",  #137 (line in Coconut source)
    "maybeToExceptT",  #138 (line in Coconut source)
    "exceptToMaybeT",  #139 (line in Coconut source)
    "liftCallCC",  #140 (line in Coconut source)
    "liftCatch",  #141 (line in Coconut source)
    "liftListen",  #142 (line in Coconut source)
    "liftPass"]  #143 (line in Coconut source)
