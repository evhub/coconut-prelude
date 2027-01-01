#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x14ba894c

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Pipes/Safe/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Pipes.Safe (the pipes-safe package): pipes with resources, which are let go of
however it all ends: because of an exception, or since something else in the
pipeline was done first.

    import prelude.Pipes.Safe.Prelude as Safe

    lines = Safe.readFile("notes.txt")  # is only opened once it's needed

    runSafeT(runEffect(lines >-> P.take(2) >-> P.stdoutLn))  # closes the file

The end of a bracket is run as soon as what's inside of it is done. If that
never gets to go on, since nobody awaits any more, it's run by runSafeT (or by
runSafeP, for a part of a pipeline).

catchP and tryP are only for what a proxy does itself, and not for what it's
connected to. Everything in Control.Monad.Catch works in a proxy too.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)

from prelude.base.classes import ByType  #22 (line in Coconut source)
from prelude.base.classes import asActionOf  #22 (line in Coconut source)
from prelude.base.classes import bind  #22 (line in Coconut source)
from prelude.base.classes import liftIO  #22 (line in Coconut source)
from prelude.base.classes import noInstance  #22 (line in Coconut source)
from prelude.base.classes import pure  #22 (line in Coconut source)
from prelude.base.classes import seqM  #22 (line in Coconut source)
from prelude.base.foldable import mapM  #25 (line in Coconut source)
from prelude.base.instances import defines  #26 (line in Coconut source)
from prelude.base.instances import method  #26 (line in Coconut source)
from prelude.base.types import Either  #27 (line in Coconut source)
from prelude.base.types import Just  #27 (line in Coconut source)
from prelude.base.types import Left  #27 (line in Coconut source)
from prelude.base.types import Maybe  #27 (line in Coconut source)
from prelude.base.types import Nothing  #27 (line in Coconut source)
from prelude.base.types import error  #27 (line in Coconut source)
import prelude.Control.Monad.Catch as _Catch  #28 (line in Coconut source)
from prelude.Control.Monad.Catch import ExitCase  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import Handler  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import SomeException  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import catch  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import catchAll  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import catchIOError  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import catchIf  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import catchJust  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import catches  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import displayException  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import fromException  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import handle  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import handleAll  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import handleIOError  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import handleIf  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import handleJust  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import mask  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import mask_  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import toException  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import tryJust  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import uninterruptibleMask  #29 (line in Coconut source)
from prelude.Control.Monad.Catch import uninterruptibleMask_  #29 (line in Coconut source)
from prelude.Control.Monad.Newtype import TransNewtype  #54 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #55 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #55 (line in Coconut source)
from prelude.Data.IORef import IORef  #56 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #56 (line in Coconut source)
from prelude.Data.IORef import newIORef  #56 (line in Coconut source)
from prelude.Pipes import Effect  #57 (line in Coconut source)
from prelude.Pipes import Proxy  #57 (line in Coconut source)
from prelude.Pipes import _Action  #57 (line in Coconut source)
from prelude.Pipes import asProxy  #57 (line in Coconut source)
from prelude.Pipes import runEffect  #57 (line in Coconut source)


class _Finalizers(_coconut.NamedTuple("_Finalizers", [("next_key", 'int'), ("actions", 'T.Mapping[int, T.Any]')])):  #60 (line in Coconut source)
    """What's still to be done at the end, by keys that go up."""  #61 (line in Coconut source)


    #: newtype Env m
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('next_key', 'actions')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        next_key: int  #60 (line in Coconut source)
        actions: T.Mapping[int, T.Any]  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (next_key, actions,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('next_key', 'actions'))  #60 (line in Coconut source)

if TYPE_CHECKING:  #65 (line in Coconut source)
    Env = _coconut.TypeAliasType("Env", 'IORef[Maybe[_Finalizers]]')  # type: _coconut.typing.TypeAlias  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    Env = _coconut_type_alias('Env', 'IORef[Maybe[_Finalizers]]', _coconut.globals())  #65 (line in Coconut source)



class ReleaseKey(_coconut.NamedTuple("ReleaseKey", [("unlock", 'int')])):  #68 (line in Coconut source)
    """
    newtype ReleaseKey
    -- what release forgets
    """  #72 (line in Coconut source)


    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('unlock',)  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        unlock: int  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unlock,) = _coconut.data_field_getters(1)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unlock',))  #68 (line in Coconut source)

_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #75 (line in Coconut source)
if TYPE_CHECKING:  #75 (line in Coconut source)
    class _coconut_data_fields_SafeT(_coconut.typing.Tuple['ReaderT[Env, _coconut_typevar_M_0, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #75 (line in Coconut source)
        __match_args__ = ('reader',)  #75 (line in Coconut source)
        def __new__(cls, reader: 'ReaderT[Env, _coconut_typevar_M_0, _coconut_typevar_A_0]'):  #75 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #75 (line in Coconut source)
        @_coconut.property  #75 (line in Coconut source)
        def reader(self) -> 'ReaderT[Env, _coconut_typevar_M_0, _coconut_typevar_A_0]':  #75 (line in Coconut source)
            raise _coconut.NotImplementedError()  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    class _coconut_data_fields_SafeT(_coconut.NamedTuple("SafeT", [("reader", 'ReaderT[Env, _coconut_typevar_M_0, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #75 (line in Coconut source)
        __slots__ = ()  #75 (line in Coconut source)
class SafeT(_coconut_data_fields_SafeT[_coconut_typevar_M_0, _coconut_typevar_A_0], TransNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #75 (line in Coconut source)
    """
    newtype SafeT m r
    -- a MonadSafe, MonadTrans, MonadIO, MonadMask, and whatever else m is
    """  #79 (line in Coconut source)


    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('reader',)  #75 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #75 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #75 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        reader: ReaderT[Env, _coconut_typevar_M_0, _coconut_typevar_A_0]  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reader,) = _coconut.data_field_getters(1)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #75 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #75 (line in Coconut source)
        __iter_getitem__ = None  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reader',))  #75 (line in Coconut source)

_nullSafeT: SafeT[T.Any, T.Any] = SafeT.__pure__(None)  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def asSafeT(m: T.Any) -> SafeT[T.Any, T.Any]:  #85 (line in Coconut source)
    """
    asSafeT :: SafeT m a -> SafeT m a
    -- resolves placeholders like pure(x), lift(m), and register(m) to SafeT
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullSafeT)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asSafeT)  #85 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def runSafeT(m: T.Any) -> T.Any:  #93 (line in Coconut source)
    """
    runSafeT :: (MonadMask m, MonadIO m) => SafeT m r -> m r
    -- runs m, and then everything that's still registered, newest first
    --  (also if some of it fails, unlike Haskell's, whose exception is raised
    --  after that)
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(_Catch.bracket)(  #100 (line in Coconut source)
        liftIO(newIORef(Just(_Finalizers(0, frozendict())))),  #101 (line in Coconut source)
        lambda env: (bind)(liftIO(atomicModifyIORef(env, _closed)), _run_all),  #102 (line in Coconut source)
        _coconut_partial(runReaderT, asSafeT(m).reader))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSafeT)  #93 (line in Coconut source)


if TYPE_CHECKING:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    def _closed(finalizers: Maybe[_Finalizers]) -> (_coconut.typing.Tuple[Maybe[_Finalizers], _coconut.typing.Sequence[T.Any]]):  #107 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
        if _coconut.isinstance(finalizers, Just) and _coconut.bool():  #109 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(finalizers))[0]  #109 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _Finalizers)  #109 (line in Coconut source)
            actions = _coconut_case_item_0.actions  #109 (line in Coconut source)
            return (Nothing(), [actions[key] for key in sorted(actions, reverse=True)])  #110 (line in Coconut source)
        return error("runSafeT's resources were freed by another")  #111 (line in Coconut source)


else:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    @_coconut_match_params('1 finalizers', {"finalizers": 'Maybe[_Finalizers]', "return": '(_coconut.typing.Tuple[Maybe[_Finalizers], _coconut.typing.Sequence[T.Any]])'})  #107 (line in Coconut source)
    def _closed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #107 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
        if not _coconut_match_check_0:  #109 (line in Coconut source)
            if _coconut_match_args_len == 1:  #109 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #109 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #109 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #109 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #109 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, _Finalizers):  #109 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Finalizers and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, _Finalizers, '_Finalizers', 2)  #109 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #109 (line in Coconut source)
                                _coconut_match_set_name_actions = _coconut_match_temp_3[1]  #109 (line in Coconut source)
                                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                                    _coconut_match_check_0 = True  #109 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #109 (line in Coconut source)
                        _coconut_match_check_0 = None  #109 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                actions = _coconut_match_set_name_actions  #109 (line in Coconut source)

                return (Nothing(), [actions[key] for key in sorted(actions, reverse=True)])  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)

                return _coconut_tail_call_of(error)("runSafeT's resources were freed by another")  #111 (line in Coconut source)



        if not _coconut_match_check_0:  #107 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _closed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #107 (line in Coconut source)




@_coconut_tco  #114 (line in Coconut source)
def _run_all(actions: _coconut.typing.Sequence[T.Any]) -> T.Any:  #114 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mapM(_coconut_complex_partial(_Catch.try_, {1: BaseException}, 2, ()), actions), (lambda results: (  #115 (line in Coconut source)
        next((throwM(r.x) for r in results if (isinstance)(r, Left)), pure(())))))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_all)  #114 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def runSafeP(effect: Effect[T.Any]) -> Effect[T.Any]:  #120 (line in Coconut source)
    """
    runSafeP :: (MonadMask m, MonadIO m) => Effect (SafeT m) r -> Effect' m r
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(_Action)(runSafeT(runEffect(effect)))  #124 (line in Coconut source)


# Everything that a MonadSafe can do is an action of a SafeT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSafeP)  #120 (line in Coconut source)


if TYPE_CHECKING:  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    def _liftSafeT_at(m: SafeT[T.Any, T.Any], example: T.Any) -> T.Any:  #130 (line in Coconut source)

        if _coconut.isinstance(example, SafeT):  #132 (line in Coconut source)
            return m  #132 (line in Coconut source)
        _coconut_case_example_0 = example  #133 (line in Coconut source)
        if (defines)(_coconut_case_example_0, "__lift__"):  #133 (line in Coconut source)
            return method(_coconut_case_example_0, "__lift__")(liftSafeT(m))  #134 (line in Coconut source)
        _coconut_case_example_1 = _coconut_sentinel  #135 (line in Coconut source)
        return noInstance("MonadSafe", _coconut_case_example_1)  #135 (line in Coconut source)


else:  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    @_coconut_match_params('0 m, example', {"m": 'SafeT[T.Any, T.Any]', "example": 'T.Any', "return": 'T.Any'})  #130 (line in Coconut source)
    def _liftSafeT_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #130 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #130 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #130 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #130 (line in Coconut source)
        if not _coconut_match_check_1:  #132 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #132 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #132 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[1], SafeT):  #132 (line in Coconut source)
                    if not _coconut_match_kwargs:  #132 (line in Coconut source)
                        _coconut_match_check_1 = True  #132 (line in Coconut source)
            if _coconut_match_check_1:  #132 (line in Coconut source)
                m = _coconut_match_set_name_m  #132 (line in Coconut source)

                return m  #132 (line in Coconut source)

        if not _coconut_match_check_1:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #133 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #133 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #133 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_4  #133 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_5  #133 (line in Coconut source)
                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                    _coconut_match_check_1 = True  #133 (line in Coconut source)
            if _coconut_match_check_1:  #133 (line in Coconut source)
                m = _coconut_match_set_name_m  #133 (line in Coconut source)
                example = _coconut_match_set_name_example  #133 (line in Coconut source)
                if (defines)(example, "__lift__"):  #133 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(liftSafeT(m))  #134 (line in Coconut source)
                else:  #133 (line in Coconut source)
                    _coconut_match_check_1 = False  #133 (line in Coconut source)

        if not _coconut_match_check_1:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #135 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_6  #135 (line in Coconut source)
                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                    _coconut_match_check_1 = True  #135 (line in Coconut source)
            if _coconut_match_check_1:  #135 (line in Coconut source)
                example = _coconut_match_set_name_example  #135 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadSafe", example)  #135 (line in Coconut source)



        if _coconut_match_check_1 is False:  #130 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _liftSafeT_at', _coconut_match_args, _coconut_match_kwargs)  #130 (line in Coconut source)




@_coconut_tco  #138 (line in Coconut source)
def liftSafeT(m: SafeT[T.Any, T.Any]) -> T.Any:  #138 (line in Coconut source)
    """
    liftSafeT -- (not in Haskell: an action of a SafeT, in any MonadSafe,
    --  which are SafeT and the transformers over it, such as Proxy)
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("liftSafeT", _coconut_partial(_liftSafeT_at, m))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftSafeT)  #138 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def liftBase(m: T.Any) -> T.Any:  #146 (line in Coconut source)
    """
    liftBase :: MonadSafe m => Base m r -> m r
    -- an action of the monad that the SafeT is over
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(liftSafeT)(SafeT.__lift__(m))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftBase)  #146 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _with_finalizers(  #154 (line in Coconut source)
    name: str,  #155 (line in Coconut source)
    func: _coconut.typing.Callable[[_Finalizers], (_coconut.typing.Tuple[_Finalizers, T.Any])]  #156 (line in Coconut source)
    ) -> T.Any:  #157 (line in Coconut source)
    if TYPE_CHECKING:  #159 (line in Coconut source)
        @_coconut_tco  #159 (line in Coconut source)
        def _coconut_where_changed_0(finalizers: Maybe[_Finalizers]) -> (_coconut.typing.Tuple[Maybe[_Finalizers], T.Any]):  #159 (line in Coconut source)

            _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
            if _coconut.isinstance(finalizers, Just):  #161 (line in Coconut source)
                now = _coconut.data_fields_tuple(_coconut.fields_of(Just)(finalizers))[0]  #161 (line in Coconut source)
                _coconut_where_after_0, _coconut_where_result_0 = func(now)  #162 (line in Coconut source)
                return (Just(_coconut_where_after_0), _coconut_where_result_0)  #161 (line in Coconut source)

            return error(f"{name}: SafeT block is closed")  #163 (line in Coconut source)


    else:  #159 (line in Coconut source)
        @_coconut_tco  #159 (line in Coconut source)
        @_coconut_match_params('1 finalizers', {"finalizers": 'Maybe[_Finalizers]', "return": '(_coconut.typing.Tuple[Maybe[_Finalizers], T.Any])'}, closure={"Maybe": lambda: Maybe, "_Finalizers": lambda: _Finalizers, "_coconut": lambda: _coconut, "T": lambda: T})  #159 (line in Coconut source)
        def _coconut_where_changed_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #159 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #159 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #159 (line in Coconut source)
            if not _coconut_match_check_2:  #161 (line in Coconut source)
                if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #161 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #161 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #161 (line in Coconut source)
                            _coconut_match_set_name_now = _coconut_match_temp_8[0]  #161 (line in Coconut source)
                            if not _coconut_match_kwargs:  #161 (line in Coconut source)
                                _coconut_match_check_2 = True  #161 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #161 (line in Coconut source)
                            _coconut_match_check_2 = None  #161 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_7, Just, 'Just', 1, ())  #161 (line in Coconut source)
                if _coconut_match_check_2:  #161 (line in Coconut source)
                    now = _coconut_match_set_name_now  #161 (line in Coconut source)

                    _coconut_where_after_0, _coconut_where_result_0 = func(now)  #162 (line in Coconut source)
                    return (Just(_coconut_where_after_0), _coconut_where_result_0)  #161 (line in Coconut source)


            if not _coconut_match_check_2:  #163 (line in Coconut source)
                if _coconut_match_args_len == 1:  #163 (line in Coconut source)
                    if not _coconut_match_kwargs:  #163 (line in Coconut source)
                        _coconut_match_check_2 = True  #163 (line in Coconut source)
                if _coconut_match_check_2:  #163 (line in Coconut source)

                    return _coconut_tail_call_of(error)(f"{name}: SafeT block is closed")  #163 (line in Coconut source)



            if not _coconut_match_check_2:  #159 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def changed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #159 (line in Coconut source)




    return _coconut_tail_call_of(liftSafeT)(SafeT(ReaderT(lambda env: liftIO(atomicModifyIORef(env, _coconut_where_changed_0)))))  #158 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_finalizers)  #154 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def register(action: T.Any) -> T.Any:  #166 (line in Coconut source)
    """
    register :: MonadSafe m => Base m () -> m ReleaseKey
    -- something to do at the end of the SafeT
    """  #170 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #171 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)
        if TYPE_CHECKING:  #171 (line in Coconut source)
            _coconut_match_set_name_key = _coconut.unmatched  #171 (line in Coconut source)
            _coconut_match_set_name_actions = _coconut.unmatched  #171 (line in Coconut source)
            key = _coconut.unmatched  #171 (line in Coconut source)
            actions = _coconut.unmatched  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #172 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (_Finalizers(key, actions))', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_args[0]  #171 (line in Coconut source)
        if not (_coconut.isinstance(_coconut_match_temp_9, _Finalizers)):  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (_Finalizers(key, actions))', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _Finalizers and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, _Finalizers, '_Finalizers', 2)  #171 (line in Coconut source)
        if _coconut_match_temp_10 is None:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (_Finalizers(key, actions))', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)
        _coconut_match_set_name_key = _coconut_match_temp_10[0]  #171 (line in Coconut source)
        _coconut_match_set_name_actions = _coconut_match_temp_10[1]  #171 (line in Coconut source)
        if _coconut_match_kwargs:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (_Finalizers(key, actions))', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)
        key = _coconut_match_set_name_key  #171 (line in Coconut source)
        actions = _coconut_match_set_name_actions  #171 (line in Coconut source)
        return (_Finalizers(key + 1, {**actions, key: action}), ReleaseKey(key))  #172 (line in Coconut source)

    return _coconut_tail_call_of(_with_finalizers)("register", _coconut_lambda_0)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(register)  #166 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def release(key: ReleaseKey) -> T.Any:  #176 (line in Coconut source)
    """
    release :: MonadSafe m => ReleaseKey -> m ()
    -- forgets about something that was registered, without doing it
    """  #180 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #181 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #181 (line in Coconut source)
        if TYPE_CHECKING:  #181 (line in Coconut source)
            _coconut_match_set_name_next_key = _coconut.unmatched  #181 (line in Coconut source)
            _coconut_match_set_name_actions = _coconut.unmatched  #181 (line in Coconut source)
            next_key = _coconut.unmatched  #181 (line in Coconut source)
            actions = _coconut.unmatched  #181 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #182 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #181 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #181 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (_Finalizers(next_key, actions))', _coconut_match_args, _coconut_match_kwargs)  #181 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_match_args[0]  #181 (line in Coconut source)
        if not (_coconut.isinstance(_coconut_match_temp_11, _Finalizers)):  #181 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (_Finalizers(next_key, actions))', _coconut_match_args, _coconut_match_kwargs)  #181 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _Finalizers and _coconut.len(_coconut_match_temp_11) == 2 else _coconut_match_data_fields(_coconut_match_temp_11, _Finalizers, '_Finalizers', 2)  #181 (line in Coconut source)
        if _coconut_match_temp_12 is None:  #181 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (_Finalizers(next_key, actions))', _coconut_match_args, _coconut_match_kwargs)  #181 (line in Coconut source)
        _coconut_match_set_name_next_key = _coconut_match_temp_12[0]  #181 (line in Coconut source)
        _coconut_match_set_name_actions = _coconut_match_temp_12[1]  #181 (line in Coconut source)
        if _coconut_match_kwargs:  #181 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (_Finalizers(next_key, actions))', _coconut_match_args, _coconut_match_kwargs)  #181 (line in Coconut source)
        next_key = _coconut_match_set_name_next_key  #181 (line in Coconut source)
        actions = _coconut_match_set_name_actions  #181 (line in Coconut source)
        return (_Finalizers(  #182 (line in Coconut source)
                next_key, frozendict({k: m for k, m in actions.items() if k != key.unlock})), ())  #183 (line in Coconut source)

    return _coconut_tail_call_of(_with_finalizers)("release", _coconut_lambda_1)  #181 (line in Coconut source)


# Brackets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(release)  #176 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def onException(m: T.Any, action: T.Any) -> T.Any:  #192 (line in Coconut source)
    """
    onException :: (MonadSafe m) => m a -> Base m b -> m a
    -- does action if m throws something, or never gets to its end
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of((bind))(register(action), (lambda key: (bind)(m, (lambda r: (seqM)(release(key), pure(r))))))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onException)  #192 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def finally_(m: T.Any, after: T.Any) -> T.Any:  #200 (line in Coconut source)
    """
    finally :: (MonadSafe m) => m a -> Base m b -> m a
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(bracket_)(pure(()), after, m)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finally_)  #200 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def bracket(before: T.Any, after: _coconut.typing.Callable[[T.Any], T.Any], action: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #207 (line in Coconut source)
    """
    bracket :: (MonadSafe m) => Base m a -> (a -> Base m b) -> (a -> m c) -> m c
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: (bind)(liftBase(before), (lambda x:  #211 (line in Coconut source)
        ((bind)(onException(restore((bind)(pure(x), action)), after(x)),  #212 (line in Coconut source)
            (lambda r: (seqM)(liftBase(after(x)), pure(r))))))))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket)  #207 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def bracket_(before: T.Any, after: T.Any, action: T.Any) -> T.Any:  #218 (line in Coconut source)
    """
    bracket_ :: (MonadSafe m) => Base m a -> Base m b -> m c -> m c
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(before, lambda _: after, lambda _: action)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket_)  #218 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def bracketOnError(  #225 (line in Coconut source)
    before: T.Any,  #226 (line in Coconut source)
    after: _coconut.typing.Callable[[T.Any], T.Any],  #227 (line in Coconut source)
    action: _coconut.typing.Callable[[T.Any], T.Any]  #228 (line in Coconut source)
    ) -> T.Any:  #229 (line in Coconut source)
    """
    bracketOnError :: (MonadSafe m) => Base m a -> (a -> Base m b) -> (a -> m c) -> m c
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: (bind)(liftBase(before),  #233 (line in Coconut source)
        (lambda x: onException(restore((bind)(pure(x), action)), after(x)))))  #234 (line in Coconut source)


# Exceptions in a proxy:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketOnError)  #225 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #241 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #241 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #241 (line in Coconut source)

@_coconut_tco  #247 (line in Coconut source)
def tryP(  #241 (line in Coconut source)
    p: Proxy[_coconut_typevar_A_1, _coconut_typevar_B_0, _coconut_typevar_R_0],  #242 (line in Coconut source)
    exc_type: T.Any=Exception  #243 (line in Coconut source)
    ) -> Proxy[_coconut_typevar_A_1, _coconut_typevar_B_0, Either[T.Any, _coconut_typevar_R_0]]:  #244 (line in Coconut source)
    """
    tryP :: (MonadSafe m, Exception e) => Proxy a' a b' b m r -> Proxy a' a b' b m (Either e r)
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(_Catch.try_)(asProxy(p), exc_type)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryP)  #241 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #251 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #251 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #251 (line in Coconut source)

@_coconut_tco  #258 (line in Coconut source)
def catchP(  #251 (line in Coconut source)
    p: Proxy[_coconut_typevar_A_2, _coconut_typevar_B_1, _coconut_typevar_R_1],  #252 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_2, _coconut_typevar_B_1, _coconut_typevar_R_1]]  #253 (line in Coconut source)
    ) -> Proxy[_coconut_typevar_A_2, _coconut_typevar_B_1, _coconut_typevar_R_1]:  #254 (line in Coconut source)
    """
    catchP :: (MonadSafe m, Exception e) => Proxy a' a b' b m r -> (e -> Proxy a' a b' b m r) -> Proxy a' a b' b m r
    -- catches the type of exceptions that handler's parameter is annotated with
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(catch)(asProxy(p), handler)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchP)  #251 (line in Coconut source)


__all__ = [  #262 (line in Coconut source)
    "SafeT",  #263 (line in Coconut source)
    "asSafeT",  #264 (line in Coconut source)
    "runSafeT",  #265 (line in Coconut source)
    "runSafeP",  #266 (line in Coconut source)
    "ReleaseKey",  #267 (line in Coconut source)
    "liftSafeT",  #268 (line in Coconut source)
    "liftBase",  #269 (line in Coconut source)
    "register",  #270 (line in Coconut source)
    "release",  #271 (line in Coconut source)
    "onException",  #272 (line in Coconut source)
    "tryP",  #273 (line in Coconut source)
    "catchP",  #274 (line in Coconut source)
    "finally_",  #275 (line in Coconut source)
    "bracket",  #276 (line in Coconut source)
    "bracket_",  #277 (line in Coconut source)
    "bracketOnError",  #278 (line in Coconut source)
    "Env",  #279 (line in Coconut source)
    "ExitCase",  #280 (line in Coconut source)
    "Handler",  #281 (line in Coconut source)
    "SomeException",  #282 (line in Coconut source)
    "catch",  #283 (line in Coconut source)
    "catchAll",  #284 (line in Coconut source)
    "catchIOError",  #285 (line in Coconut source)
    "catchIf",  #286 (line in Coconut source)
    "catchJust",  #287 (line in Coconut source)
    "catches",  #288 (line in Coconut source)
    "displayException",  #289 (line in Coconut source)
    "fromException",  #290 (line in Coconut source)
    "handle",  #291 (line in Coconut source)
    "handleAll",  #292 (line in Coconut source)
    "handleIOError",  #293 (line in Coconut source)
    "handleIf",  #294 (line in Coconut source)
    "handleJust",  #295 (line in Coconut source)
    "mask",  #296 (line in Coconut source)
    "mask_",  #297 (line in Coconut source)
    "throwM",  #298 (line in Coconut source)
    "toException",  #299 (line in Coconut source)
    "tryJust",  #300 (line in Coconut source)
    "uninterruptibleMask",  #301 (line in Coconut source)
    "uninterruptibleMask_"]  #302 (line in Coconut source)
