#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa9bd66da

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../../prelude-source/Control/Monad/Catch/Pure.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Catch.Pure: the CatchT monad transformer, which adds
Control.Monad.Catch's exceptions to a monad that can't throw any (such as
State, or none at all: Catch), for example to test code without IO.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

import prelude.Control.Monad.Catch as _Catch  #9 (line in Coconut source)
from prelude.Control.Monad.Catch import *  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.base.classes import Monadic  #11 (line in Coconut source)
from prelude.base.classes import asActionOf  #11 (line in Coconut source)
from prelude.base.classes import liftIO  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import ExceptT  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import throwE  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import catchE  #13 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #14 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #14 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #17 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #17 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #40 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    class _coconut_data_fields_CatchT(_coconut.typing.Tuple['ExceptT'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #17 (line in Coconut source)
        __match_args__ = ('exceptT',)  #17 (line in Coconut source)
        def __new__(cls, exceptT: 'ExceptT') -> 'CatchT[_coconut.typing.Any, _coconut.typing.Any]':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
        @_coconut.property  #17 (line in Coconut source)
        def exceptT(self) -> 'ExceptT':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    class _coconut_data_fields_CatchT(_coconut.typing.NamedTuple("CatchT", [("exceptT", 'ExceptT')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #17 (line in Coconut source)
        __slots__ = ()  #17 (line in Coconut source)
class CatchT(_coconut_data_fields_CatchT[_coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #17 (line in Coconut source)
    """
    newtype CatchT m a = CatchT {runCatchT :: m (Either SomeException a)}
    -- an ExceptT whose errors are exceptions, and are for Control.Monad.Catch
    --  (so that an ExceptT over it can have errors of its own)
    """  #22 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('exceptT',)  #17 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #17 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #17 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        exceptT: ExceptT  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exceptT,) = _coconut.data_field_getters(1)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)

    @staticmethod  #23 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> CatchT[T.Any, _coconut_typevar_B_0]:  #24 (line in Coconut source)
        return CatchT(ExceptT.__pure__(x))  #24 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> CatchT[_coconut_typevar_M_0, _coconut_typevar_B_1]:  #26 (line in Coconut source)
        return CatchT(  #26 (line in Coconut source)
            self.exceptT.__fmap__(func))  #27 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], CatchT[_coconut_typevar_M_0, _coconut_typevar_B_2]]) -> CatchT[_coconut_typevar_M_0, _coconut_typevar_B_2]:  #30 (line in Coconut source)
        return CatchT(  #30 (line in Coconut source)
            self.exceptT.__bind__(lambda x: asCatchT(func(x)).exceptT))  #31 (line in Coconut source)


    @staticmethod  #34 (line in Coconut source)
    def __fail__(msg: str) -> CatchT:  #35 (line in Coconut source)
        return CatchT(throwE(ValueError(msg)))  #35 (line in Coconut source)


    @staticmethod  #37 (line in Coconut source)
    def __empty__() -> CatchT:  #38 (line in Coconut source)
        return CatchT(throwE(OSError("")))  #38 (line in Coconut source)


    @_coconut_tco  #40 (line in Coconut source)
    def __alt__(self, other: CatchT[_coconut_typevar_M_0, _coconut_typevar_B_3]) -> CatchT[_coconut_typevar_M_0, _coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #40 (line in Coconut source)
        return _coconut_tail_call_of(self.__catch__)(const(other))  #41 (line in Coconut source)


    @staticmethod  #43 (line in Coconut source)
    def __lift__(m: T.Any) -> CatchT:  #44 (line in Coconut source)
        return CatchT(ExceptT.__lift__(m))  #44 (line in Coconut source)


    @staticmethod  #46 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    def __liftIO__(io: T.Any) -> CatchT:  #47 (line in Coconut source)
        return _coconut_tail_call_of(CatchT.__lift__)(liftIO(io))  #47 (line in Coconut source)


    @staticmethod  #49 (line in Coconut source)
    def __controlT__(func: T.Any) -> CatchT:  #50 (line in Coconut source)
        return CatchT(ExceptT(func(runCatchT)))  #50 (line in Coconut source)


    @staticmethod  #52 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def __resultT__(  #53 (line in Coconut source)
        state: Either[T.Any, T.Any]  #54 (line in Coconut source)
        ) -> Maybe[T.Any]:  #55 (line in Coconut source)
        return _coconut_tail_call_of(ExceptT.__resultT__)(state)  #55 (line in Coconut source)


    @staticmethod  #57 (line in Coconut source)
    def __throwM__(exc: BaseException) -> CatchT:  #58 (line in Coconut source)
        return CatchT(throwE(exc))  #58 (line in Coconut source)


    def __catch__(self, handler: _coconut.typing.Callable[[BaseException], T.Any]) -> CatchT:  #60 (line in Coconut source)
        return CatchT(catchE(self.exceptT, lambda exc: asCatchT(handler(exc)).exceptT))  #61 (line in Coconut source)


    @staticmethod  #63 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def __mask__(body: T.Any) -> T.Any:  #64 (line in Coconut source)
        return _coconut_tail_call_of(body)(ident)  #64 (line in Coconut source)


    __uninterruptibleMask__ = __mask__  #66 (line in Coconut source)

    def __repr__(self) -> str:  #68 (line in Coconut source)
        return "<CatchT>"  #68 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exceptT',))  #68 (line in Coconut source)

@_coconut_tco  #71 (line in Coconut source)
def asCatchT(m: T.Any) -> CatchT:  #71 (line in Coconut source)
    """
    asCatchT :: CatchT m a -> CatchT m a
    -- resolves placeholders like pure(x) and lift(m) to CatchT
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, CatchT.__pure__(None))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asCatchT)  #71 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def runCatchT(m: T.Any) -> T.Any:  #79 (line in Coconut source)
    """
    runCatchT :: CatchT m a -> m (Either SomeException a)
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(runExceptT)(asCatchT(m).exceptT)  #83 (line in Coconut source)


#: type Catch = CatchT Identity
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runCatchT)  #79 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #87 (line in Coconut source)
if TYPE_CHECKING:  #87 (line in Coconut source)
    Catch = _coconut.TypeAliasType("Catch", 'CatchT[Identity, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    Catch = _coconut_type_alias('Catch', 'CatchT[Identity, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #87 (line in Coconut source)



@_coconut_tco  #90 (line in Coconut source)
def runCatch(m: T.Any) -> Either[BaseException, T.Any]:  #90 (line in Coconut source)
    """
    runCatch :: Catch a -> Either SomeException a
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(runCatchT(m))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runCatch)  #90 (line in Coconut source)


def mapCatchT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> CatchT:  #97 (line in Coconut source)
    """
    mapCatchT :: (m (Either SomeException a) -> n (Either SomeException b)) -> CatchT m a -> CatchT n b
    """  #100 (line in Coconut source)
    return CatchT(ExceptT(func(runCatchT(m))))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapCatchT)  #97 (line in Coconut source)


__all__ = [  #104 (line in Coconut source)
    "CatchT",  #105 (line in Coconut source)
    "Catch",  #106 (line in Coconut source)
    "runCatchT",  #107 (line in Coconut source)
    "runCatch",  #108 (line in Coconut source)
    "mapCatchT"]  #109 (line in Coconut source)
__all__.extend(_Catch.__all__)  # NOQA (re-exported; pyright reads this form)  #111 (line in Coconut source)
