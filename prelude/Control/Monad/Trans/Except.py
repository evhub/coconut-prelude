#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x392e107e

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Control/Monad/Trans/Except.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Except: the ExceptT monad transformer, which adds
exceptions (Left) to an inner monad.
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
from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import mempty  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import asActionOf  #9 (line in Coconut source)
from prelude.base.classes import Pure  #9 (line in Coconut source)
from prelude.base.trampoline import Bind  #10 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #11 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_callCC  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_listen  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_pass  #12 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #35 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    class _coconut_data_fields_ExceptT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #15 (line in Coconut source)
        __match_args__ = ('action',)  #15 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'ExceptT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #15 (line in Coconut source)
            raise _coconut.NotImplementedError()  #15 (line in Coconut source)
        @_coconut.property  #15 (line in Coconut source)
        def action(self) -> 'T.Any':  #15 (line in Coconut source)
            raise _coconut.NotImplementedError()  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    class _coconut_data_fields_ExceptT(_coconut.typing.NamedTuple("ExceptT", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #15 (line in Coconut source)
        __slots__ = ()  #15 (line in Coconut source)
class ExceptT(_coconut_data_fields_ExceptT[_coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #15 (line in Coconut source)
    """
    newtype ExceptT e m a = ExceptT (m (Either e a))
    -- ExceptT(m) wraps an inner monadic Either; binds are run by a loop,
    --  so long chains of binds run in constant stack space when the inner
    --  monad is pure or stack-safe itself
    """  #21 (line in Coconut source)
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

    @staticmethod  #22 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> ExceptT[T.Any, T.Any, _coconut_typevar_B_0]:  #23 (line in Coconut source)
        return ExceptT(pure(Right(x)))  #23 (line in Coconut source)


    @_coconut_tco  #25 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> ExceptT[_coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_B_1]:  #25 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda a: ExceptT(pure(Right(func(a)))))  #25 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], ExceptT[_coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_B_2]]) -> ExceptT[_coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_B_2]:  #27 (line in Coconut source)
        return ExceptT(Bind(self, func))  #27 (line in Coconut source)


    @staticmethod  #29 (line in Coconut source)
    def __fail__(msg: str) -> ExceptT:  #30 (line in Coconut source)
        return ExceptT(pure(Left(msg)))  #30 (line in Coconut source)


    @staticmethod  #32 (line in Coconut source)
    def __empty__() -> ExceptT:  #33 (line in Coconut source)
        return ExceptT(pure(Left(mempty)))  #33 (line in Coconut source)


    def __alt__(self, other: ExceptT[_coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_B_3]) -> ExceptT[_coconut_typevar_E_0, _coconut_typevar_M_0, _coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #35 (line in Coconut source)
        return ExceptT((bind)(runExceptT(self), (lambda ea: pure(ea) if (isinstance)(ea, Right) else runExceptT(other))))  #36 (line in Coconut source)


    @staticmethod  #38 (line in Coconut source)
    def __lift__(m: T.Any) -> ExceptT:  #39 (line in Coconut source)
        return ExceptT(fmap(Right, m))  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ExceptT:  #42 (line in Coconut source)
        return _coconut_tail_call_of(ExceptT.__lift__)(liftIO(io))  #42 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def __throwError__(err: T.Any) -> ExceptT:  #45 (line in Coconut source)
        return _coconut_tail_call_of(throwE)(err)  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __catchError__(self, handler: T.Any) -> ExceptT:  #47 (line in Coconut source)
        return _coconut_tail_call_of(catchE)(self, handler)  #47 (line in Coconut source)


    @staticmethod  #49 (line in Coconut source)
    def __controlT__(func: T.Any) -> ExceptT:  #50 (line in Coconut source)
        return ExceptT(func(runExceptT))  #50 (line in Coconut source)


    @staticmethod  #52 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def __resultT__(state: Either[T.Any, T.Any]) -> Maybe[T.Any]:  #53 (line in Coconut source)
        if (isinstance)(state, Right):  #54 (line in Coconut source)
            return _coconut_tail_call_of(Just)(state.x)  #54 (line in Coconut source)
        return nothing  #54 (line in Coconut source)


    def __repr__(self) -> str:  #57 (line in Coconut source)
        return "<ExceptT>"  #57 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #57 (line in Coconut source)

_nullExceptT: ExceptT = ExceptT(pure(Right(None)))  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def asExceptT(m: T.Any) -> ExceptT:  #63 (line in Coconut source)
    """
    asExceptT :: ExceptT e m a -> ExceptT e m a
    -- resolves placeholders like pure(x) and lift(m) to ExceptT
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullExceptT)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asExceptT)  #63 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _continue(ea: Either[T.Any, T.Any], next_cont: T.Any, rest: T.Tuple[T.Any, ...]) -> T.Any:  #71 (line in Coconut source)
    if (isinstance)(ea, Right):  #72 (line in Coconut source)
        return _coconut_tail_call_of(_run)(asExceptT(next_cont(ea.x)), rest)  #72 (line in Coconut source)
    return _coconut_tail_call_of(pure)(ea)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_continue)  #71 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def _run(m: ExceptT, conts: T.Tuple[T.Any, ...]) -> T.Any:  #75 (line in Coconut source)
    while True:  #75 (line in Coconut source)
        _coconut_match_to_0 = m.action  #76 (line in Coconut source)
        _coconut_match_check_0 = False  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #76 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #76 (line in Coconut source)
            inner = _coconut_sentinel  #76 (line in Coconut source)
            cont = _coconut_sentinel  #76 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Bind):  #76 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #76 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #76 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #76 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_0[1]  #76 (line in Coconut source)
                _coconut_match_check_0 = True  #76 (line in Coconut source)
        if _coconut_match_check_0:  #76 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #76 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #76 (line in Coconut source)
        if _coconut_match_check_0:  #76 (line in Coconut source)
            try:  #77 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #77 (line in Coconut source)
            except _coconut.NameError:  #77 (line in Coconut source)
                _coconut_tre_check_0 = False  #77 (line in Coconut source)
            if _coconut_tre_check_0:  #77 (line in Coconut source)
                (m, conts,) = (asExceptT(inner), (cont, conts),)  #77 (line in Coconut source)
                continue  #77 (line in Coconut source)
            else:  #77 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asExceptT(inner), (cont, conts))  #77 (line in Coconut source)

        elif TYPE_CHECKING:  #77 (line in Coconut source)
            try: assert not _coconut.isinstance(m.action, _coconut.unhandled_data_type(Bind, 2)[0] or Bind)  #77 (line in Coconut source)
            finally: pass  #77 (line in Coconut source)
        result = m.action  #78 (line in Coconut source)
        if not conts:  #79 (line in Coconut source)
            return result  #80 (line in Coconut source)
        next_cont, rest = conts  #81 (line in Coconut source)
        _coconut_match_to_1 = result  #82 (line in Coconut source)
        _coconut_match_check_1 = False  #82 (line in Coconut source)
        if TYPE_CHECKING:  #82 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #82 (line in Coconut source)
            a = _coconut_sentinel  #82 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_1, Pure):  #82 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_to_1, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #82 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1[0]  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right):  #82 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #82 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_3[0]  #82 (line in Coconut source)
                        _coconut_match_check_1 = True  #82 (line in Coconut source)
        if _coconut_match_check_1:  #82 (line in Coconut source)
            a = _coconut_match_set_name_a  #82 (line in Coconut source)
        if _coconut_match_check_1:  #82 (line in Coconut source)
            try:  #83 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #83 (line in Coconut source)
            except _coconut.NameError:  #83 (line in Coconut source)
                _coconut_tre_check_0 = False  #83 (line in Coconut source)
            if _coconut_tre_check_0:  #83 (line in Coconut source)
                (m, conts,) = (asExceptT(next_cont(a)), rest,)  #83 (line in Coconut source)
                continue  #83 (line in Coconut source)
            else:  #83 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asExceptT(next_cont(a)), rest)  #83 (line in Coconut source)

        return _coconut_tail_call_of((bind))(result, (lambda ea: _continue(ea, next_cont, rest)))  #84 (line in Coconut source)
        return None  #75 (line in Coconut source)


_coconut_recursive_func_0 = _run  #75 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #75 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def runExceptT(m: T.Any) -> T.Any:  #87 (line in Coconut source)
    """
    runExceptT :: ExceptT e m a -> m (Either e a)
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asExceptT(m), ())  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runExceptT)  #87 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #94 (line in Coconut source)

def except_(e: Either[_coconut_typevar_E_1, _coconut_typevar_A_1]) -> ExceptT[_coconut_typevar_E_1, T.Any, _coconut_typevar_A_1]:  #94 (line in Coconut source)
    """
    except :: Monad m => Either e a -> ExceptT e m a
    """  #97 (line in Coconut source)
    return ExceptT(pure(e))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(except_)  #94 (line in Coconut source)


_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #101 (line in Coconut source)

def throwE(err: _coconut_typevar_E_2) -> ExceptT[_coconut_typevar_E_2, T.Any, T.Any]:  #101 (line in Coconut source)
    """
    throwE :: Monad m => e -> ExceptT e m a
    """  #104 (line in Coconut source)
    return ExceptT(pure(Left(err)))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwE)  #101 (line in Coconut source)


def catchE(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> ExceptT:  #108 (line in Coconut source)
    """
    catchE :: Monad m => ExceptT e m a -> (e -> ExceptT e' m a) -> ExceptT e' m a
    """  #111 (line in Coconut source)
    return ExceptT((bind)(runExceptT(m), (lambda ea: runExceptT(handler(ea.x)) if (isinstance)(ea, Left) else pure(ea))))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchE)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def handleE(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ExceptT:  #115 (line in Coconut source)
    """
    handleE :: Monad m => (e -> ExceptT e' m a) -> ExceptT e m a -> ExceptT e' m a
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(catchE)(m, handler)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleE)  #115 (line in Coconut source)


def tryE(m: T.Any) -> ExceptT:  #122 (line in Coconut source)
    """
    tryE :: Monad m => ExceptT e m a -> ExceptT e m (Either e a)
    """  #125 (line in Coconut source)
    return ExceptT(fmap(Right, runExceptT(m)))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryE)  #122 (line in Coconut source)


def finallyE(m: T.Any, closer: T.Any) -> ExceptT:  #129 (line in Coconut source)
    """
    finallyE :: Monad m => ExceptT e m a -> ExceptT e m () -> ExceptT e m a
    """  #132 (line in Coconut source)
    return ExceptT((bind)(runExceptT(m), (lambda ea: (bind)(runExceptT(closer), (lambda eb: pure(ea if (isinstance)(eb, Right) else eb))))))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finallyE)  #129 (line in Coconut source)


def withExceptT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ExceptT:  #136 (line in Coconut source)
    """
    withExceptT :: Functor m => (e -> e') -> ExceptT e m a -> ExceptT e' m a
    """  #139 (line in Coconut source)
    return ExceptT(fmap(lambda ea: Left(func(ea.x)) if (isinstance)(ea, Left) else ea, runExceptT(m)))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withExceptT)  #136 (line in Coconut source)


def mapExceptT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ExceptT:  #143 (line in Coconut source)
    """
    mapExceptT :: (m (Either e a) -> n (Either e' b)) -> ExceptT e m a -> ExceptT e' n b
    """  #146 (line in Coconut source)
    return ExceptT(func(runExceptT(m)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapExceptT)  #143 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def onE(m: T.Any, handler: T.Any) -> ExceptT:  #150 (line in Coconut source)
    """
    onE :: Monad m => ExceptT e m a -> ExceptT e m b -> ExceptT e m a
    -- runs handler, and then fails with m's error (or handler's, if it has
    --  one), if m fails
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(catchE)(m, lambda err: asExceptT(handler).__bind__(lambda _: throwE(err)))  #156 (line in Coconut source)


# Except e = ExceptT e Identity:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(onE)  #150 (line in Coconut source)


_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #161 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #161 (line in Coconut source)
if TYPE_CHECKING:  #161 (line in Coconut source)
    Except = _coconut.TypeAliasType("Except", 'ExceptT[_coconut_typevar_E_3, Identity, _coconut_typevar_A_2]', type_params=(_coconut_typevar_E_3, _coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    Except = _coconut_type_alias('Except', 'ExceptT[_coconut_typevar_E_3, Identity, _coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_E_3, _coconut_typevar_A_2,))  #161 (line in Coconut source)



@_coconut_tco  #164 (line in Coconut source)
def runExcept(m: T.Any) -> Either[T.Any, T.Any]:  #164 (line in Coconut source)
    """
    runExcept :: Except e a -> Either e a
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(runExceptT(m))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runExcept)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def mapExcept(func: _coconut.typing.Callable[[Either[T.Any, T.Any]], Either[T.Any, T.Any]], m: T.Any) -> ExceptT:  #171 (line in Coconut source)
    """
    mapExcept :: (Either e a -> Either e' b) -> Except e a -> Except e' b
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(mapExceptT)(_coconut_base_compose(runIdentity, (func, 0, False), (pure, 0, False)), m)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapExcept)  #171 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def withExcept(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ExceptT:  #178 (line in Coconut source)
    """
    withExcept :: (e -> e') -> Except e a -> Except e' a
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(withExceptT)(func, m)  #182 (line in Coconut source)


# Lifting other operations (see Control.Monad.Signatures for their types):

#: liftCallCC :: CallCC m a' b' -> CallCC (ExceptT m) a b
#: -- where a' is what the inner monad returns for an a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withExcept)  #178 (line in Coconut source)


liftCallCC = _coconut_partial(_lift_callCC, ExceptT)  #189 (line in Coconut source)

#: liftListen :: Monad m => Listen w m a' -> Listen w (ExceptT m) a
liftListen = _coconut_partial(_lift_listen, ExceptT)  #192 (line in Coconut source)

#: liftPass :: Monad m => Pass w m a' -> Pass w (ExceptT m) a
liftPass = _coconut_partial(_lift_pass, ExceptT)  #195 (line in Coconut source)


__all__ = [  #198 (line in Coconut source)
    "ExceptT",  #199 (line in Coconut source)
    "asExceptT",  #200 (line in Coconut source)
    "runExceptT",  #201 (line in Coconut source)
    "except_",  #202 (line in Coconut source)
    "throwE",  #203 (line in Coconut source)
    "catchE",  #204 (line in Coconut source)
    "handleE",  #205 (line in Coconut source)
    "tryE",  #206 (line in Coconut source)
    "finallyE",  #207 (line in Coconut source)
    "withExceptT",  #208 (line in Coconut source)
    "mapExceptT",  #209 (line in Coconut source)
    "onE",  #210 (line in Coconut source)
    "Except",  #211 (line in Coconut source)
    "runExcept",  #212 (line in Coconut source)
    "mapExcept",  #213 (line in Coconut source)
    "withExcept",  #214 (line in Coconut source)
    "liftCallCC",  #215 (line in Coconut source)
    "liftListen",  #216 (line in Coconut source)
    "liftPass"]  #217 (line in Coconut source)
