#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeafb63e5

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../prelude-source/RIO/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
RIO.Internal: what RIO's modules share: the RIO type itself, and environments
that have things in them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
import dataclasses as _dataclasses  #7 (line in Coconut source)

from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import asActionOf  #9 (line in Coconut source)
from prelude.base.classes import liftA2  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.classes import mempty  #9 (line in Coconut source)
from prelude.base.classes import noInstance  #9 (line in Coconut source)
from prelude.base.instances import defines  #18 (line in Coconut source)
from prelude.base.instances import method  #18 (line in Coconut source)
from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.Control.Lens import Lens  #21 (line in Coconut source)
from prelude.Control.Lens import field  #21 (line in Coconut source)
from prelude.Control.Lens import lens  #21 (line in Coconut source)
from prelude.Control.Lens.Getter import view as _view  #22 (line in Coconut source)
from prelude.Control.Lens.Setter import set as _set  #23 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import lifted  #24 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import ask  #25 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import asks  #25 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #26 (line in Coconut source)
from prelude.Data.IORef import newIORef  #27 (line in Coconut source)
from prelude.Data.IORef import readIORef  #27 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #27 (line in Coconut source)


# RIO:


_coconut_typevar_Env_0 = _coconut.typing.TypeVar("_coconut_typevar_Env_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #45 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_fields_RIO(_coconut.typing.Tuple['ReaderT'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Env_0, _coconut_typevar_A_0]):  #33 (line in Coconut source)
        __match_args__ = ('unRIO',)  #33 (line in Coconut source)
        def __new__(cls, unRIO: 'ReaderT') -> 'RIO[_coconut.typing.Any, _coconut.typing.Any]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def unRIO(self) -> 'ReaderT':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_RIO(_coconut.typing.NamedTuple("RIO", [("unRIO", 'ReaderT')]), _coconut.typing.Generic[_coconut_typevar_Env_0, _coconut_typevar_A_0]):  #33 (line in Coconut source)
        __slots__ = ()  #33 (line in Coconut source)
class RIO(_coconut_data_fields_RIO[_coconut_typevar_Env_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_Env_0, _coconut_typevar_A_0]):  #33 (line in Coconut source)
    """
    newtype RIO env a = RIO { unRIO :: ReaderT env IO a }
    -- an IO action that can use an environment. What else it can do depends
    --  on what the environment has: with a LogFunc it can log, with a state
    --  reference it's a MonadState, and with a write reference a MonadWriter
    """  #39 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('unRIO',)  #33 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        unRIO: ReaderT  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unRIO,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

    @staticmethod  #40 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> RIO[T.Any, _coconut_typevar_B_0]:  #41 (line in Coconut source)
        return RIO(ReaderT.__pure__(x))  #41 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> RIO[_coconut_typevar_Env_0, _coconut_typevar_B_1]:  #43 (line in Coconut source)
        return RIO(self.unRIO.__fmap__(func))  #43 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], RIO[_coconut_typevar_Env_0, _coconut_typevar_B_2]]) -> RIO[_coconut_typevar_Env_0, _coconut_typevar_B_2]:  #45 (line in Coconut source)
        return RIO(  #45 (line in Coconut source)
            self.unRIO.__bind__(lambda x: asRIO(func(x)).unRIO))  #46 (line in Coconut source)


    @staticmethod  #49 (line in Coconut source)
    def __fail__(msg: str) -> RIO:  #50 (line in Coconut source)
        return RIO(ReaderT.__fail__(msg))  #50 (line in Coconut source)


    @staticmethod  #52 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def __mempty__() -> RIO:  #53 (line in Coconut source)
        return _coconut_tail_call_of(RIO.__pure__)(mempty)  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> RIO:  #55 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, asRIO(other))  #55 (line in Coconut source)


    @staticmethod  #57 (line in Coconut source)
    def __liftIO__(io: T.Any) -> RIO:  #58 (line in Coconut source)
        return RIO(ReaderT.__liftIO__(io))  #58 (line in Coconut source)


    @staticmethod  #60 (line in Coconut source)
    def __reader__(func: T.Any) -> RIO:  #61 (line in Coconut source)
        return RIO(ReaderT.__reader__(func))  #61 (line in Coconut source)


    def __local__(self, func: T.Any) -> RIO:  #63 (line in Coconut source)
        return RIO(self.unRIO.__local__(func))  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    def __controlT__(func: T.Any) -> RIO:  #66 (line in Coconut source)
        return RIO(ReaderT(lambda env: func(_coconut_partial(runRIO, env))))  #66 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def __resultT__(state: T.Any) -> Maybe[T.Any]:  #69 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state)  #69 (line in Coconut source)


    @staticmethod  #71 (line in Coconut source)
    def __withRunInIO__(inner: T.Any) -> RIO:  #72 (line in Coconut source)
        return RIO(ReaderT(lambda env: inner(_coconut_partial(runRIO, env))))  #72 (line in Coconut source)


    @staticmethod  #74 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def __state__(func: T.Any) -> RIO:  #75 (line in Coconut source)
        return _coconut_tail_call_of(_with_ref)(stateRefL, lambda ref: _stateful(ref, func))  #75 (line in Coconut source)


    @staticmethod  #77 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def __writer__(aw: (_coconut.typing.Tuple[T.Any, T.Any])) -> RIO:  #78 (line in Coconut source)
        x, w = aw  #79 (line in Coconut source)
        return _coconut_tail_call_of(_with_ref)(writeRefL, lambda ref: _stateful(ref, lambda seen: (x, mappend(seen, w))))  #80 (line in Coconut source)


    @_coconut_tco  #82 (line in Coconut source)
    def __listen__(self) -> RIO:  #82 (line in Coconut source)
        return _coconut_tail_call_of(_with_ref(  #82 (line in Coconut source)
            writeRefL,  #83 (line in Coconut source)
            lambda ref: _stateful(ref, lambda seen: (seen, seen))  #84 (line in Coconut source)
            ).__bind__)(lambda before: self.__bind__(lambda x: _with_ref(  #85 (line in Coconut source)
            writeRefL,  #86 (line in Coconut source)
            lambda ref: _stateful(ref, lambda after: ((x, after), before)))))  #87 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __pass__(self) -> RIO:  #90 (line in Coconut source)
        if TYPE_CHECKING:  #90 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_with_ref(  #90 (line in Coconut source)
                writeRefL,  #91 (line in Coconut source)
                lambda ref: _stateful(ref, lambda seen: (x, func(seen))))) for  #92 (line in Coconut source)
                [x, func] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #90 (line in Coconut source)
        else:  #90 (line in Coconut source)
            @_coconut_tco  #90 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #90 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)
                _coconut_match_check_0 = False  #90 (line in Coconut source)
                if TYPE_CHECKING:  #90 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #90 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #90 (line in Coconut source)
                    x = _coconut_sentinel  #90 (line in Coconut source)
                    func = _coconut_sentinel  #90 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #90 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #90 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
                if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #90 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #90 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0[0]  #90 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_0[1]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
                if _coconut_match_check_0:  #90 (line in Coconut source)
                    x = _coconut_match_set_name_x  #90 (line in Coconut source)
                    func = _coconut_match_set_name_func  #90 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #90 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __pass__(self) -> RIO = self.__bind__((def ((x, func)) => _with_ref(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #90 (line in Coconut source)
                if _coconut_match_check_0 is False:  #90 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __pass__(self) -> RIO = self.__bind__((def ((x, func)) => _with_ref(', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)
                return _coconut_tail_call_of(_with_ref)(  #90 (line in Coconut source)
                    writeRefL,  #91 (line in Coconut source)
                    lambda ref: _stateful(ref, lambda seen: (x, func(seen))))  #92 (line in Coconut source)

        return _coconut_tail_call_of(self.__bind__)((((lambda _coconut_lambda_arg_0: ([(_with_ref(  #90 (line in Coconut source)
            writeRefL,  #91 (line in Coconut source)
            lambda ref: _stateful(ref, lambda seen: (x, func(seen))))) for  #92 (line in Coconut source)
            [x, func] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #90 (line in Coconut source)


    def __repr__(self) -> str:  #95 (line in Coconut source)
        return "<RIO>"  #95 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unRIO',))  #95 (line in Coconut source)

_nullRIO: RIO = RIO.__pure__(None)  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def asRIO(m: T.Any) -> RIO:  #101 (line in Coconut source)
    """
    asRIO :: RIO env a -> RIO env a
    -- resolves placeholders like pure(x), liftIO(io), and logInfo(msg) to RIO
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullRIO)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asRIO)  #101 (line in Coconut source)


_coconut_typevar_Env_1 = _coconut.typing.TypeVar("_coconut_typevar_Env_1", infer_variance=True)  #109 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #109 (line in Coconut source)

def rio(func: _coconut.typing.Callable[[_coconut_typevar_Env_1], IO[_coconut_typevar_A_1]]) -> RIO[_coconut_typevar_Env_1, _coconut_typevar_A_1]:  #109 (line in Coconut source)
    """
    rio :: (env -> IO a) -> RIO env a
    -- an action from a function (which is RIO . ReaderT in Haskell)
    """  #113 (line in Coconut source)
    return RIO(ReaderT(func))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rio)  #109 (line in Coconut source)


_coconut_typevar_Env_2 = _coconut.typing.TypeVar("_coconut_typevar_Env_2", infer_variance=True)  #117 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def runRIO(env: _coconut_typevar_Env_2, m: _coconut.typing.Union[RIO[_coconut_typevar_Env_2, _coconut_typevar_A_2], T.Any]) -> IO[_coconut_typevar_A_2]:  #117 (line in Coconut source)
    """
    runRIO :: MonadIO m => env -> RIO env a -> m a
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(asRIO(m).unRIO, env)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRIO)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def liftRIO(m: RIO[T.Any, T.Any]) -> T.Any:  #124 (line in Coconut source)
    """
    liftRIO :: (MonadIO m, MonadReader env m) => RIO env a -> m a
    -- does m in some other monad with its environment
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(ask.__bind__)(lambda env: liftIO(runRIO(env, m)))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftRIO)  #124 (line in Coconut source)


_coconut_typevar_Outer_0 = _coconut.typing.TypeVar("_coconut_typevar_Outer_0", infer_variance=True)  #132 (line in Coconut source)
_coconut_typevar_Inner_0 = _coconut.typing.TypeVar("_coconut_typevar_Inner_0", infer_variance=True)  #132 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #132 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def mapRIO(  #132 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_Outer_0], _coconut_typevar_Inner_0],  #133 (line in Coconut source)
    m: _coconut.typing.Union[RIO[_coconut_typevar_Inner_0, _coconut_typevar_A_3], T.Any]  #134 (line in Coconut source)
    ) -> RIO[_coconut_typevar_Outer_0, _coconut_typevar_A_3]:  #135 (line in Coconut source)
    """
    mapRIO :: (outer -> inner) -> RIO inner a -> RIO outer a
    -- m, with the environment that func gets from the one there is
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(rio)(lambda outer: runRIO(func(outer), m))  #140 (line in Coconut source)


# Lenses, for environments:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapRIO)  #132 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def view(l: T.Any, *s: T.Any) -> T.Any:  #146 (line in Coconut source)
    """
    view :: MonadReader s m => Getting a s a -> m a
    -- what a lens is on in the environment: await view(logFuncL). (Like
    --  Haskell's, whose functions are readers too, it can also be given what
    --  to look at: view(l, s))
    """  #152 (line in Coconut source)
    if s:  #153 (line in Coconut source)
        return _coconut_tail_call_of(_view)(l, *s)  #153 (line in Coconut source)
    return _coconut_tail_call_of(asks)(_coconut_partial(_view, l))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(view)  #146 (line in Coconut source)


def _field_names(env: T.Any) -> _coconut.typing.Iterable[str]:  # type: ignore  #156 (line in Coconut source)
    return (env._fields if (isinstance)(env, tuple) and hasattr(env, "_fields") else [f.name for f in _dataclasses.fields(env)] if _dataclasses.is_dataclass(env) else [])  # type: ignore  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_names)  # type: ignore  #156 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def _found(tp: type, name: str, env: T.Any) -> _coconut.typing.Optional[Lens]:  #163 (line in Coconut source)
    """A lens from env onto its value of a type, if it has one."""  #164 (line in Coconut source)
    if (isinstance)(env, tp):  #165 (line in Coconut source)
        return ident  #166 (line in Coconut source)
    if (defines)(env, name):  #167 (line in Coconut source)
        return _coconut_tail_call_of(method(env, name))()  #168 (line in Coconut source)
    parts = [(field_name, getattr(env, field_name)) for field_name in _field_names(env)]  #169 (line in Coconut source)
    direct = [field(field_name) for field_name, part in parts if (isinstance)(part, tp)]  #170 (line in Coconut source)
    if len(direct) > 1:  #171 (line in Coconut source)
        raise TypeError(  #172 (line in Coconut source)
            f"{type(env).__name__} has more than one {tp.__name__}, so it needs a static {name} method that returns a lens")  #173 (line in Coconut source)
    if direct:  #175 (line in Coconut source)
        return direct[0]  #176 (line in Coconut source)
    nested = (  #177 (line in Coconut source)
        _coconut_forward_compose(inner, field(field_name))  #178 (line in Coconut source)
        for field_name, part in parts  #179 (line in Coconut source)
        for inner in (_found(tp, name, part),)  #180 (line in Coconut source)
        if inner is not None)  #181 (line in Coconut source)
    return next(nested, None)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #163 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def has(tp: type, class_name: str, name: str) -> Lens:  #186 (line in Coconut source)
    """
    has(tp, class_name, name) is Haskell's usual class of environments that
    have a value of a type, as the lens that's its one method:

        class HasConfig env where
            configL :: Lens' env Config

        configL = has(Config, "HasConfig", "__configL__")

    An instance is a type's static __configL__ method, which returns a lens.
    But an environment rarely needs one: a Config itself is an instance, and
    so is a data type (or a namedtuple or dataclass) with a field that's a
    Config, or with a field that has one.
    """  #200 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    def _coconut_where_at_0(env: T.Any) -> T.Any:  #202 (line in Coconut source)
        found = _found(tp, name, env)  #203 (line in Coconut source)
        if found is not None:  #204 (line in Coconut source)
            return found  #204 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)(class_name, env)  #204 (line in Coconut source)


# References:


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_at_0, None, lambda: {"T": lambda: T})  #202 (line in Coconut source)


    return _coconut_tail_call_of(lens)(lambda env: _view(_coconut_where_at_0(env), env), lambda env, x: _set(_coconut_where_at_0(env), x, env))  #201 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(has)  #186 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #210 (line in Coconut source)
if TYPE_CHECKING:  #210 (line in Coconut source)
    class _coconut_data_fields_SomeRef(_coconut.typing.Tuple['IO[_coconut_typevar_A_4]', '_coconut.typing.Callable[[_coconut_typevar_A_4], IO[Unit]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #210 (line in Coconut source)
        __match_args__ = ('get', 'put')  #210 (line in Coconut source)
        def __new__(cls, get: 'IO[_coconut_typevar_A_4]', put: '_coconut.typing.Callable[[_coconut_typevar_A_4], IO[Unit]]'):  #210 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #210 (line in Coconut source)
        @_coconut.property  #210 (line in Coconut source)
        def get(self) -> 'IO[_coconut_typevar_A_4]':  #210 (line in Coconut source)
            raise _coconut.NotImplementedError()  #210 (line in Coconut source)
        @_coconut.property  #210 (line in Coconut source)
        def put(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_4], IO[Unit]]':  #210 (line in Coconut source)
            raise _coconut.NotImplementedError()  #210 (line in Coconut source)
else:  #210 (line in Coconut source)
    class _coconut_data_fields_SomeRef(_coconut.typing.NamedTuple("SomeRef", [("get", 'IO[_coconut_typevar_A_4]'), ("put", '_coconut.typing.Callable[[_coconut_typevar_A_4], IO[Unit]]')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #210 (line in Coconut source)
        __slots__ = ()  #210 (line in Coconut source)
class SomeRef(_coconut_data_fields_SomeRef[_coconut_typevar_A_4], _coconut.typing.Generic[_coconut_typevar_A_4]):  #210 (line in Coconut source)
    """
    data SomeRef a
    -- a reference to a value, whatever it's kept in: SomeRef(get, put)
    """  #214 (line in Coconut source)
    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('get', 'put')  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        get: IO[_coconut_typevar_A_4]  #210 (line in Coconut source)
        put: _coconut.typing.Callable[[_coconut_typevar_A_4], IO[Unit]]  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (get, put,) = _coconut.data_field_getters(2)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)

    def __repr__(self) -> str:  #215 (line in Coconut source)
        return "<SomeRef>"  #215 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('get', 'put'))  #215 (line in Coconut source)

@lifted  #218 (line in Coconut source)
@_coconut_tco  #219 (line in Coconut source)
def newSomeRef(x: T.Any) -> IO[SomeRef[T.Any]]:  #219 (line in Coconut source)
    """
    newSomeRef :: MonadIO m => a -> m (SomeRef a)
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(x).__fmap__)(lambda ref: SomeRef(readIORef(ref), _coconut_partial(writeIORef, ref)))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newSomeRef)  #218 (line in Coconut source)


newUnboxedSomeRef = newSomeRef  #226 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def readSomeRef(ref: SomeRef[T.Any]) -> T.Any:  #229 (line in Coconut source)
    """
    readSomeRef :: MonadIO m => SomeRef a -> m a
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(ref.get)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readSomeRef)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def writeSomeRef(ref: SomeRef[T.Any], x: T.Any) -> T.Any:  #236 (line in Coconut source)
    """
    writeSomeRef :: MonadIO m => SomeRef a -> a -> m ()
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(ref.put(x))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeSomeRef)  #236 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def modifySomeRef(ref: SomeRef[T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #243 (line in Coconut source)
    """
    modifySomeRef :: MonadIO m => SomeRef a -> (a -> a) -> m ()
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(_stateful(ref, lambda x: ((), func(x))))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifySomeRef)  #243 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #250 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #250 (line in Coconut source)

@_coconut_tco  #250 (line in Coconut source)
def _stateful(ref: SomeRef[_coconut_typevar_S_0], func: _coconut.typing.Callable[[_coconut_typevar_S_0], (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut_typevar_S_0])]) -> IO[_coconut_typevar_A_5]:  #250 (line in Coconut source)
    if TYPE_CHECKING:  #251 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(ref.put(s).__fmap__(lambda _: x)) for [x, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #251 (line in Coconut source)
    else:  #251 (line in Coconut source)
        @_coconut_tco  #251 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #251 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #251 (line in Coconut source)
            _coconut_match_check_1 = False  #251 (line in Coconut source)
            if TYPE_CHECKING:  #251 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #251 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #251 (line in Coconut source)
                x = _coconut_sentinel  #251 (line in Coconut source)
                s = _coconut_sentinel  #251 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #251 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #251 (line in Coconut source)
            if _coconut_match_args_len == 1:  #251 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #251 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #251 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #251 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_1[1]  #251 (line in Coconut source)
                    if not _coconut_match_kwargs:  #251 (line in Coconut source)
                        _coconut_match_check_1 = True  #251 (line in Coconut source)
            if _coconut_match_check_1:  #251 (line in Coconut source)
                x = _coconut_match_set_name_x  #251 (line in Coconut source)
                s = _coconut_match_set_name_s  #251 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #251 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'ref.get.__fmap__(func).__bind__((def ((x, s)) => ref.put(s).__fmap__(_ => x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #251 (line in Coconut source)
            if _coconut_match_check_1 is False:  #251 (line in Coconut source)
                raise _coconut_FunctionMatchError('ref.get.__fmap__(func).__bind__((def ((x, s)) => ref.put(s).__fmap__(_ => x)))', _coconut_match_args, _coconut_match_kwargs)  #251 (line in Coconut source)
            return _coconut_tail_call_of(ref.put(s).__fmap__)(lambda _: x)  #251 (line in Coconut source)

    return _coconut_tail_call_of(ref.get.__fmap__(func).__bind__)((((lambda _coconut_lambda_arg_0: ([(ref.put(s).__fmap__(lambda _: x)) for [x, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #251 (line in Coconut source)


#: class HasStateRef s env | env -> s where
#:     stateRefL :: Lens' env (SomeRef s)
#: -- environments that make RIO a MonadState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stateful)  #250 (line in Coconut source)


stateRefL: Lens = has(SomeRef, "HasStateRef", "__stateRefL__")  #257 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #257 (line in Coconut source)

#: class HasWriteRef w env | env -> w where
#:     writeRefL :: Lens' env (SomeRef w)
#: -- environments that make RIO a MonadWriter
writeRefL: Lens = has(SomeRef, "HasWriteRef", "__writeRefL__")  #262 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #262 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def _with_ref(  #265 (line in Coconut source)
    l: Lens,  #266 (line in Coconut source)
    func: _coconut.typing.Callable[[SomeRef[T.Any]], IO[T.Any]]  #267 (line in Coconut source)
    ) -> RIO:  #268 (line in Coconut source)
    return _coconut_tail_call_of(rio)(lambda env: func(_view(l, env)))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_ref)  #265 (line in Coconut source)


__all__ = [  #271 (line in Coconut source)
    "RIO",  #272 (line in Coconut source)
    "asRIO",  #273 (line in Coconut source)
    "rio",  #274 (line in Coconut source)
    "runRIO",  #275 (line in Coconut source)
    "liftRIO",  #276 (line in Coconut source)
    "mapRIO",  #277 (line in Coconut source)
    "view",  #278 (line in Coconut source)
    "has",  #279 (line in Coconut source)
    "SomeRef",  #280 (line in Coconut source)
    "newSomeRef",  #281 (line in Coconut source)
    "newUnboxedSomeRef",  #282 (line in Coconut source)
    "readSomeRef",  #283 (line in Coconut source)
    "writeSomeRef",  #284 (line in Coconut source)
    "modifySomeRef",  #285 (line in Coconut source)
    "stateRefL",  #286 (line in Coconut source)
    "writeRefL"]  #287 (line in Coconut source)
