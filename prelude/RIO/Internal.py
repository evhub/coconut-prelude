#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xea3de579

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
import dataclasses as _dataclasses  #7 (line in Coconut source)

from prelude.base.classes import asActionOf  #9 (line in Coconut source)
from prelude.base.classes import liftA2  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.classes import mempty  #9 (line in Coconut source)
from prelude.base.classes import noInstance  #9 (line in Coconut source)
from prelude.base.instances import defines  #10 (line in Coconut source)
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.Control.Lens import Lens  #13 (line in Coconut source)
from prelude.Control.Lens import field  #13 (line in Coconut source)
from prelude.Control.Lens import lens  #13 (line in Coconut source)
from prelude.Control.Lens.Getter import view as _view  #14 (line in Coconut source)
from prelude.Control.Lens.Setter import set as _set  #15 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import lifted  #16 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import ask  #17 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import asks  #17 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #19 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #19 (line in Coconut source)
from prelude.Data.IORef import newIORef  #20 (line in Coconut source)
from prelude.Data.IORef import readIORef  #20 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #20 (line in Coconut source)


# RIO:


_coconut_typevar_Env_0 = _coconut.typing.TypeVar("_coconut_typevar_Env_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    class _coconut_data_fields_RIO(_coconut.typing.Tuple['ReaderT[_coconut_typevar_Env_0, IO, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Env_0, _coconut_typevar_A_0]):  #26 (line in Coconut source)
        __match_args__ = ('unRIO',)  #26 (line in Coconut source)
        def __new__(cls, unRIO: 'ReaderT[_coconut_typevar_Env_0, IO, _coconut_typevar_A_0]'):  #26 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def unRIO(self) -> 'ReaderT[_coconut_typevar_Env_0, IO, _coconut_typevar_A_0]':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    class _coconut_data_fields_RIO(_coconut.NamedTuple("RIO", [("unRIO", 'ReaderT[_coconut_typevar_Env_0, IO, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_Env_0, _coconut_typevar_A_0]):  #26 (line in Coconut source)
        __slots__ = ()  #26 (line in Coconut source)
class RIO(_coconut_data_fields_RIO[_coconut_typevar_Env_0, _coconut_typevar_A_0], MonadNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_Env_0, _coconut_typevar_A_0]):  #26 (line in Coconut source)
    """
    newtype RIO env a = RIO { unRIO :: ReaderT env IO a }
    -- an IO action that can use an environment. What else it can do depends
    --  on what the environment has: with a LogFunc it can log, with a state
    --  reference it's a MonadState, and with a write reference a MonadWriter
    """  #32 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('unRIO',)  #26 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        unRIO: ReaderT[_coconut_typevar_Env_0, IO, _coconut_typevar_A_0]  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unRIO,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #26 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #26 (line in Coconut source)
        __iter_getitem__ = None  #26 (line in Coconut source)

    @staticmethod  #33 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    def __mempty__() -> RIO:  #34 (line in Coconut source)
        return _coconut_tail_call_of(RIO.__pure__)(mempty)  #34 (line in Coconut source)


    @_coconut_tco  #36 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> RIO:  #36 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, asRIO(other))  #36 (line in Coconut source)


    @staticmethod  #38 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def __state__(func: T.Any) -> RIO:  #39 (line in Coconut source)
        return _coconut_tail_call_of(_with_ref)(stateRefL, lambda ref: _stateful(ref, func))  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def __writer__(aw: (_coconut.typing.Tuple[T.Any, T.Any])) -> RIO:  #42 (line in Coconut source)
        x, w = aw  #43 (line in Coconut source)
        return _coconut_tail_call_of(_with_ref)(writeRefL, lambda ref: _stateful(ref, lambda seen: (x, mappend(seen, w))))  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __listen__(self) -> RIO:  #46 (line in Coconut source)
        return _coconut_tail_call_of(_with_ref(  #46 (line in Coconut source)
            writeRefL,  #47 (line in Coconut source)
            lambda ref: _stateful(ref, lambda seen: (seen, seen))  #48 (line in Coconut source)
            ).__bind__)(lambda before: self.__bind__(lambda x: _with_ref(  #49 (line in Coconut source)
            writeRefL,  #50 (line in Coconut source)
            lambda ref: _stateful(ref, lambda after: ((x, after), before)))))  #51 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __pass__(self) -> RIO:  #54 (line in Coconut source)
        if TYPE_CHECKING:  #54 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_with_ref(  #54 (line in Coconut source)
                writeRefL,  #55 (line in Coconut source)
                lambda ref: _stateful(ref, lambda seen: (x, func(seen))))) for  #56 (line in Coconut source)
                [x, func] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #54 (line in Coconut source)
        else:  #54 (line in Coconut source)
            @_coconut_tco  #54 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #54 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
                if TYPE_CHECKING:  #54 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #54 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut.unmatched  #54 (line in Coconut source)
                    x = _coconut.unmatched  #54 (line in Coconut source)
                    func = _coconut.unmatched  #54 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #54 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #54 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #54 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, func))', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #54 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #54 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, func))', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #54 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0[1]  #54 (line in Coconut source)
                if _coconut_match_kwargs:  #54 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, func))', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)
                x = _coconut_match_set_name_x  #54 (line in Coconut source)
                func = _coconut_match_set_name_func  #54 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #54 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, func))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #54 (line in Coconut source)
                return _coconut_tail_call_of(_with_ref)(  #54 (line in Coconut source)
                    writeRefL,  #55 (line in Coconut source)
                    lambda ref: _stateful(ref, lambda seen: (x, func(seen))))  #56 (line in Coconut source)

        return _coconut_tail_call_of(self.__bind__)((((lambda _coconut_lambda_arg_0: ([(_with_ref(  #54 (line in Coconut source)
            writeRefL,  #55 (line in Coconut source)
            lambda ref: _stateful(ref, lambda seen: (x, func(seen))))) for  #56 (line in Coconut source)
            [x, func] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #54 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unRIO',))  #54 (line in Coconut source)

_nullRIO: RIO = RIO.__pure__(None)  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def asRIO(m: T.Any) -> RIO:  #63 (line in Coconut source)
    """
    asRIO :: RIO env a -> RIO env a
    -- resolves placeholders like pure(x), liftIO(io), and logInfo(msg) to RIO
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullRIO)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asRIO)  #63 (line in Coconut source)


_coconut_typevar_Env_1 = _coconut.typing.TypeVar("_coconut_typevar_Env_1", infer_variance=True)  #71 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #71 (line in Coconut source)

def rio(func: _coconut.typing.Callable[[_coconut_typevar_Env_1], IO[_coconut_typevar_A_1]]) -> RIO[_coconut_typevar_Env_1, _coconut_typevar_A_1]:  #71 (line in Coconut source)
    """
    rio :: (env -> IO a) -> RIO env a
    -- an action from a function (which is RIO . ReaderT in Haskell)
    """  #75 (line in Coconut source)
    return RIO(ReaderT(func))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rio)  #71 (line in Coconut source)


_coconut_typevar_Env_2 = _coconut.typing.TypeVar("_coconut_typevar_Env_2", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def runRIO(env: _coconut_typevar_Env_2, m: _coconut.typing.Union[RIO[_coconut_typevar_Env_2, _coconut_typevar_A_2], T.Any]) -> IO[_coconut_typevar_A_2]:  #79 (line in Coconut source)
    """
    runRIO :: MonadIO m => env -> RIO env a -> m a
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(asRIO(m).unRIO, env)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRIO)  #79 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def liftRIO(m: RIO[T.Any, T.Any]) -> T.Any:  #86 (line in Coconut source)
    """
    liftRIO :: (MonadIO m, MonadReader env m) => RIO env a -> m a
    -- does m in some other monad with its environment
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(ask.__bind__)(lambda env: liftIO(runRIO(env, m)))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftRIO)  #86 (line in Coconut source)


_coconut_typevar_Outer_0 = _coconut.typing.TypeVar("_coconut_typevar_Outer_0", infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_Inner_0 = _coconut.typing.TypeVar("_coconut_typevar_Inner_0", infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #94 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def mapRIO(  #94 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_Outer_0], _coconut_typevar_Inner_0],  #95 (line in Coconut source)
    m: _coconut.typing.Union[RIO[_coconut_typevar_Inner_0, _coconut_typevar_A_3], T.Any]  #96 (line in Coconut source)
    ) -> RIO[_coconut_typevar_Outer_0, _coconut_typevar_A_3]:  #97 (line in Coconut source)
    """
    mapRIO :: (outer -> inner) -> RIO inner a -> RIO outer a
    -- m, with the environment that func gets from the one there is
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(rio)(lambda outer: runRIO(func(outer), m))  #102 (line in Coconut source)


# Lenses, for environments:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapRIO)  #94 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def view(l: T.Any, *s: T.Any) -> T.Any:  #108 (line in Coconut source)
    """
    view :: MonadReader s m => Getting a s a -> m a
    -- what a lens is on in the environment: await view(logFuncL). (Like
    --  Haskell's, whose functions are readers too, it can also be given what
    --  to look at: view(l, s))
    """  #114 (line in Coconut source)
    if s:  #115 (line in Coconut source)
        return _coconut_tail_call_of(_view)(l, *s)  #115 (line in Coconut source)
    return _coconut_tail_call_of(asks)(_coconut_partial(_view, l))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(view)  #108 (line in Coconut source)


def _field_names(env: T.Any) -> _coconut.typing.Iterable[str]:  # type: ignore  #118 (line in Coconut source)
    return (env._fields if (_coconut.isinstance)(env, tuple) and hasattr(env, "_fields") else [f.name for f in _dataclasses.fields(env)] if _dataclasses.is_dataclass(env) else [])  # type: ignore  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_names)  # type: ignore  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def _found(tp: type, name: str, env: T.Any) -> _coconut.typing.Optional[Lens]:  #125 (line in Coconut source)
    """A lens from env onto its value of a type, if it has one."""  #126 (line in Coconut source)
    if (isinstance)(env, tp):  #127 (line in Coconut source)
        return ident  #128 (line in Coconut source)
    if (defines)(env, name):  #129 (line in Coconut source)
        return _coconut_tail_call_of(method(env, name))()  #130 (line in Coconut source)
    parts = [(field_name, getattr(env, field_name)) for field_name in _field_names(env)]  #131 (line in Coconut source)
    direct = [field(field_name) for field_name, part in parts if (isinstance)(part, tp)]  #132 (line in Coconut source)
    if len(direct) > 1:  #133 (line in Coconut source)
        raise TypeError(  #134 (line in Coconut source)
            f"{type(env).__name__} has more than one {tp.__name__}, so it needs a static {name} method that returns a lens")  #135 (line in Coconut source)
    if direct:  #137 (line in Coconut source)
        return direct[0]  #138 (line in Coconut source)
    nested = (  #139 (line in Coconut source)
        _coconut_forward_compose(inner, field(field_name))  #140 (line in Coconut source)
        for field_name, part in parts  #141 (line in Coconut source)
        for inner in (_found(tp, name, part),)  #142 (line in Coconut source)
        if inner is not None)  #143 (line in Coconut source)
    return next(nested, None)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #125 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def has(tp: type, class_name: str, name: str) -> Lens:  #148 (line in Coconut source)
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
    """  #162 (line in Coconut source)
    @_coconut_tco  #163 (line in Coconut source)
    def _coconut_where_at_0(env: T.Any) -> T.Any:  #164 (line in Coconut source)
        found = _found(tp, name, env)  #165 (line in Coconut source)
        if found is not None:  #166 (line in Coconut source)
            return found  #166 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)(class_name, env)  #166 (line in Coconut source)


    # References:


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_at_0, None, lambda: {"T": lambda: T})  #164 (line in Coconut source)


    return _coconut_tail_call_of(lens)(lambda env: _view(_coconut_where_at_0(env), env), lambda env, x: _set(_coconut_where_at_0(env), x, env))  #163 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(has)  #148 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #172 (line in Coconut source)
if TYPE_CHECKING:  #172 (line in Coconut source)
    class _coconut_data_fields_SomeRef(_coconut.typing.Tuple['IO[_coconut_typevar_A_4]', '_coconut.typing.Callable[[_coconut_typevar_A_4], IO[Unit]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #172 (line in Coconut source)
        __match_args__ = ('get', 'put')  #172 (line in Coconut source)
        def __new__(cls, get: 'IO[_coconut_typevar_A_4]', put: '_coconut.typing.Callable[[_coconut_typevar_A_4], IO[Unit]]'):  #172 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #172 (line in Coconut source)
        @_coconut.property  #172 (line in Coconut source)
        def get(self) -> 'IO[_coconut_typevar_A_4]':  #172 (line in Coconut source)
            raise _coconut.NotImplementedError()  #172 (line in Coconut source)
        @_coconut.property  #172 (line in Coconut source)
        def put(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_4], IO[Unit]]':  #172 (line in Coconut source)
            raise _coconut.NotImplementedError()  #172 (line in Coconut source)
else:  #172 (line in Coconut source)
    class _coconut_data_fields_SomeRef(_coconut.NamedTuple("SomeRef", [("get", 'IO[_coconut_typevar_A_4]'), ("put", '_coconut.typing.Callable[[_coconut_typevar_A_4], IO[Unit]]')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #172 (line in Coconut source)
        __slots__ = ()  #172 (line in Coconut source)
class SomeRef(_coconut_data_fields_SomeRef[_coconut_typevar_A_4], _coconut.typing.Generic[_coconut_typevar_A_4]):  #172 (line in Coconut source)
    """
    data SomeRef a
    -- a reference to a value, whatever it's kept in: SomeRef(get, put)
    """  #176 (line in Coconut source)
    __slots__ = ()  #172 (line in Coconut source)
    _coconut_is_data = True  #172 (line in Coconut source)
    __match_args__ = ('get', 'put')  #172 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #172 (line in Coconut source)
    def __eq__(self, other):  #172 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #172 (line in Coconut source)
    def __hash__(self):  #172 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        get: IO[_coconut_typevar_A_4]  #172 (line in Coconut source)
        put: _coconut.typing.Callable[[_coconut_typevar_A_4], IO[Unit]]  #172 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #172 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #172 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #172 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #172 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #172 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (get, put,) = _coconut.data_field_getters(2)  #172 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #172 (line in Coconut source)

    def __repr__(self) -> str:  #177 (line in Coconut source)
        return "<SomeRef>"  #177 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('get', 'put'))  #177 (line in Coconut source)

@lifted  #180 (line in Coconut source)
@_coconut_tco  #181 (line in Coconut source)
@_coconut_lazy_annotated  #181 (line in Coconut source)
def newSomeRef(x: T.Any) -> IO[SomeRef[T.Any]]:  #181 (line in Coconut source)
    """
    newSomeRef :: MonadIO m => a -> m (SomeRef a)
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(x).__fmap__)(lambda ref: SomeRef(readIORef(ref), _coconut_partial(writeIORef, ref)))  #185 (line in Coconut source)



newUnboxedSomeRef = newSomeRef  #188 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def readSomeRef(ref: SomeRef[T.Any]) -> T.Any:  #191 (line in Coconut source)
    """
    readSomeRef :: MonadIO m => SomeRef a -> m a
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(ref.get)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readSomeRef)  #191 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def writeSomeRef(ref: SomeRef[T.Any], x: T.Any) -> T.Any:  #198 (line in Coconut source)
    """
    writeSomeRef :: MonadIO m => SomeRef a -> a -> m ()
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(ref.put(x))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeSomeRef)  #198 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def modifySomeRef(ref: SomeRef[T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #205 (line in Coconut source)
    """
    modifySomeRef :: MonadIO m => SomeRef a -> (a -> a) -> m ()
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(_stateful(ref, lambda x: ((), func(x))))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifySomeRef)  #205 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #212 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #212 (line in Coconut source)

@_coconut_tco  #213 (line in Coconut source)
def _stateful(ref: SomeRef[_coconut_typevar_S_0], func: _coconut.typing.Callable[[_coconut_typevar_S_0], (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut_typevar_S_0])]) -> IO[_coconut_typevar_A_5]:  #212 (line in Coconut source)
    if TYPE_CHECKING:  #213 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(ref.put(s).__fmap__(lambda _: x)) for [x, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #213 (line in Coconut source)
    else:  #213 (line in Coconut source)
        @_coconut_tco  #213 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #213 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #213 (line in Coconut source)
                _coconut_match_set_name_s = _coconut.unmatched  #213 (line in Coconut source)
                x = _coconut.unmatched  #213 (line in Coconut source)
                s = _coconut.unmatched  #213 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #213 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #213 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #213 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, s))', _coconut_match_args, _coconut_match_kwargs)  #213 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #213 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #213 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, s))', _coconut_match_args, _coconut_match_kwargs)  #213 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #213 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_1[1]  #213 (line in Coconut source)
            if _coconut_match_kwargs:  #213 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, s))', _coconut_match_args, _coconut_match_kwargs)  #213 (line in Coconut source)
            x = _coconut_match_set_name_x  #213 (line in Coconut source)
            s = _coconut_match_set_name_s  #213 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #213 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, s))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #213 (line in Coconut source)
            return _coconut_tail_call_of(ref.put(s).__fmap__)(lambda _: x)  #213 (line in Coconut source)

    return _coconut_tail_call_of(ref.get.__fmap__(func).__bind__)((((lambda _coconut_lambda_arg_0: ([(ref.put(s).__fmap__(lambda _: x)) for [x, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #213 (line in Coconut source)


#: class HasStateRef s env | env -> s where
#:     stateRefL :: Lens' env (SomeRef s)
#: -- environments that make RIO a MonadState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stateful)  #212 (line in Coconut source)


stateRefL: Lens = has(SomeRef, "HasStateRef", "__stateRefL__")  #219 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #219 (line in Coconut source)

#: class HasWriteRef w env | env -> w where
#:     writeRefL :: Lens' env (SomeRef w)
#: -- environments that make RIO a MonadWriter
writeRefL: Lens = has(SomeRef, "HasWriteRef", "__writeRefL__")  #224 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #224 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def _with_ref(  #227 (line in Coconut source)
    l: Lens,  #228 (line in Coconut source)
    func: _coconut.typing.Callable[[SomeRef[T.Any]], IO[T.Any]]  #229 (line in Coconut source)
    ) -> RIO:  #230 (line in Coconut source)
    return _coconut_tail_call_of(rio)(lambda env: func(_view(l, env)))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_ref)  #227 (line in Coconut source)


__all__ = [  #233 (line in Coconut source)
    "RIO",  #234 (line in Coconut source)
    "asRIO",  #235 (line in Coconut source)
    "rio",  #236 (line in Coconut source)
    "runRIO",  #237 (line in Coconut source)
    "liftRIO",  #238 (line in Coconut source)
    "mapRIO",  #239 (line in Coconut source)
    "view",  #240 (line in Coconut source)
    "has",  #241 (line in Coconut source)
    "SomeRef",  #242 (line in Coconut source)
    "newSomeRef",  #243 (line in Coconut source)
    "newUnboxedSomeRef",  #244 (line in Coconut source)
    "readSomeRef",  #245 (line in Coconut source)
    "writeSomeRef",  #246 (line in Coconut source)
    "modifySomeRef",  #247 (line in Coconut source)
    "stateRefL",  #248 (line in Coconut source)
    "writeRefL"]  #249 (line in Coconut source)
