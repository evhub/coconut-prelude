#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x540d90c2

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Control/Concurrent/Extra.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.Extra (the extra package): locks, variables, barriers, and
actions that run once, along with everything in Control.Concurrent.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.classes import void  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.types import either  #10 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Control.Concurrent")  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Control.Concurrent import *  # NOQA (re-exported)  #11 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #11 (line in Coconut source)
import prelude.Control.Concurrent as _Concurrent  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import swapMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import withMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar_  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryTakeMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryPutMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryReadMVar  #13 (line in Coconut source)
from prelude.Control.Exception import try_  #27 (line in Coconut source)
from prelude.Control.Exception import throwIO  #27 (line in Coconut source)
from prelude.Control.Exception import finally_  #27 (line in Coconut source)
from prelude.Control.Exception import mask  #27 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)

def withNumCapabilities(_: int, action: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #30 (line in Coconut source)
    """
    withNumCapabilities :: Int -> IO a -> IO a
    -- (Python has no such setting, so this just runs action)
    """  #34 (line in Coconut source)
    return action  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withNumCapabilities)  #30 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #38 (line in Coconut source)

@_coconut_tco  #43 (line in Coconut source)
def once(action: IO[_coconut_typevar_A_1]) -> IO[IO[_coconut_typevar_A_1]]:  #38 (line in Coconut source)
    """
    once :: IO a -> IO (IO a)
    -- an action that runs action the first time, and then gives (or raises)
    --  the same thing again
    """  #43 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newMVar(nothing),  #44 (line in Coconut source)
        (lambda var: pure((bind)(modifyMVar(var, _coconut_partial(_remember, action)), _coconut_partial(either, throwIO, pure)))))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #38 (line in Coconut source)


if TYPE_CHECKING:  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def _remember(action: IO[T.Any], m: Maybe[T.Any]) -> IO[(_coconut.typing.Tuple[Maybe[Either], Either])]:  #49 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
        if _coconut.isinstance(m, Just):  #51 (line in Coconut source)
            _coconut_case_result_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(m))[0]  #51 (line in Coconut source)
            _coconut_case_m_0 = m  #51 (line in Coconut source)
            return IO(lambda: (_coconut_case_m_0, _coconut_case_result_0))  #51 (line in Coconut source)
        return (bind)(try_(action), (lambda result: pure((Just(result), result))))  #52 (line in Coconut source)


else:  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    @_coconut_match_params('0 action, m', {"action": 'IO[T.Any]', "m": 'Maybe[T.Any]', "return": 'IO[(_coconut.typing.Tuple[Maybe[Either], Either])]'})  #49 (line in Coconut source)
    def _remember(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #49 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #49 (line in Coconut source)
        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #51 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #51 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_0  #51 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #51 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_1[0]  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_0 = True  #51 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #51 (line in Coconut source)
                        _coconut_match_check_0 = None  #51 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                m = _coconut_match_set_name_m  #51 (line in Coconut source)
                result = _coconut_match_set_name_result  #51 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: (m, result))  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("action" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_args[0]  #52 (line in Coconut source)
                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                    _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                action = _coconut_match_set_name_action  #52 (line in Coconut source)

                return _coconut_tail_call_of((bind))(try_(action), (lambda result: pure((Just(result), result))))  #52 (line in Coconut source)



        if not _coconut_match_check_0:  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _remember', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #49 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #55 (line in Coconut source)

@_coconut_tco  #59 (line in Coconut source)
def onceFork(action: IO[_coconut_typevar_A_2]) -> IO[IO[_coconut_typevar_A_2]]:  #55 (line in Coconut source)
    """
    onceFork :: IO a -> IO (IO a)
    -- once, but it starts running action in another thread right away
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of((bind))(once(action), (lambda run: (seqM)(forkIO(void(try_(run))), pure(run))))  #60 (line in Coconut source)


# Locks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onceFork)  #55 (line in Coconut source)


class Lock(_coconut.NamedTuple("Lock", [("var", 'MVar[Unit]')])):  #66 (line in Coconut source)
    """
    data Lock
    """  #69 (line in Coconut source)


    #: newLock :: IO Lock
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('var',)  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        var: MVar[Unit]  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (var,) = _coconut.data_field_getters(1)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('var',))  #66 (line in Coconut source)

newLock: IO[Lock] = (bind)(newMVar(()), (lambda var: IO(lambda: Lock(var))))  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #76 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def withLock(lock: Lock, action: IO[_coconut_typevar_A_3]) -> IO[_coconut_typevar_A_3]:  #76 (line in Coconut source)
    """
    withLock :: Lock -> IO a -> IO a
    -- only one of the actions using a lock runs at a time
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(withMVar)(lock.var, const(action))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withLock)  #76 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def withLockTry(lock: Lock, action: IO[_coconut_typevar_A_4]) -> IO[Maybe[_coconut_typevar_A_4]]:  #84 (line in Coconut source)
    """
    withLockTry :: Lock -> IO a -> IO (Maybe a)
    -- withLock, but gives Nothing if something else has the lock
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: (bind)(tryTakeMVar(lock.var), (lambda m:  #89 (line in Coconut source)
        ((finally_)(((bind)(restore(action), (lambda x: IO(lambda: Just(x))))), putMVar(  #90 (line in Coconut source)
            lock.var, ())) if  #91 (line in Coconut source)
        (isinstance)(m, Just)  #93 (line in Coconut source)
        else IO(lambda: nothing)))))  #94 (line in Coconut source)


# Vars (MVars that are never empty):

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withLockTry)  #84 (line in Coconut source)


Var = MVar  #100 (line in Coconut source)
newVar = newMVar  #101 (line in Coconut source)
readVar = readMVar  #102 (line in Coconut source)
modifyVar = modifyMVar  #103 (line in Coconut source)
modifyVar_ = modifyMVar_  # (also extra's modifyVar_', since Python is strict)  #104 (line in Coconut source)
withVar = withMVar  #105 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def writeVar(var: MVar[_coconut_typevar_A_5], x: _coconut_typevar_A_5) -> IO[Unit]:  #108 (line in Coconut source)
    """
    writeVar :: Var a -> a -> IO ()
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(void)(swapMVar(var, x))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeVar)  #108 (line in Coconut source)


writeVar_ = writeVar  #115 (line in Coconut source)


# Barriers:


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #121 (line in Coconut source)
if TYPE_CHECKING:  #121 (line in Coconut source)
    class _coconut_data_fields_Barrier(_coconut.typing.Tuple['MVar[_coconut_typevar_A_6]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_6]):  #121 (line in Coconut source)
        __match_args__ = ('var',)  #121 (line in Coconut source)
        def __new__(cls, var: 'MVar[_coconut_typevar_A_6]'):  #121 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #121 (line in Coconut source)
        @_coconut.property  #121 (line in Coconut source)
        def var(self) -> 'MVar[_coconut_typevar_A_6]':  #121 (line in Coconut source)
            raise _coconut.NotImplementedError()  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    class _coconut_data_fields_Barrier(_coconut.NamedTuple("Barrier", [("var", 'MVar[_coconut_typevar_A_6]')]), _coconut.typing.Generic[_coconut_typevar_A_6]):  #121 (line in Coconut source)
        __slots__ = ()  #121 (line in Coconut source)
class Barrier(_coconut_data_fields_Barrier[_coconut_typevar_A_6], _coconut.typing.Generic[_coconut_typevar_A_6]):  #121 (line in Coconut source)
    """
    newtype Barrier a = Barrier (Var a)
    -- a value that's given once, and that any number of threads can wait for
    """  #125 (line in Coconut source)


    #: newBarrier :: IO (Barrier a)
    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ('var',)  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        var: MVar[_coconut_typevar_A_6]  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #121 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (var,) = _coconut.data_field_getters(1)  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('var',))  #121 (line in Coconut source)

newBarrier: IO[Barrier[T.Any]] = (bind)(newEmptyMVar, (lambda var: IO(lambda: Barrier(var))))  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #132 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def signalBarrier(barrier: Barrier[_coconut_typevar_A_7], x: _coconut_typevar_A_7) -> IO[Unit]:  #132 (line in Coconut source)
    """
    signalBarrier :: Barrier a -> a -> IO ()
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of((bind))(tryPutMVar(barrier.var, x), (lambda ok: (  #136 (line in Coconut source)
        pure(()) if ok  #137 (line in Coconut source)
        else IO(  #138 (line in Coconut source)
            lambda: error(  #139 (line in Coconut source)
                "Control.Concurrent.Extra.signalBarrier: the barrier has already been signaled")))))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signalBarrier)  #132 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def waitBarrier(barrier: Barrier[_coconut_typevar_A_8]) -> IO[_coconut_typevar_A_8]:  #146 (line in Coconut source)
    """
    waitBarrier :: Barrier a -> IO a
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(readMVar)(barrier.var)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitBarrier)  #146 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def waitBarrierMaybe(barrier: Barrier[_coconut_typevar_A_9]) -> IO[Maybe[_coconut_typevar_A_9]]:  #153 (line in Coconut source)
    """
    waitBarrierMaybe :: Barrier a -> IO (Maybe a)
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(tryReadMVar)(barrier.var)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitBarrierMaybe)  #153 (line in Coconut source)


__all__ = [  #160 (line in Coconut source)
    "withNumCapabilities",  #161 (line in Coconut source)
    "once",  #162 (line in Coconut source)
    "onceFork",  #163 (line in Coconut source)
    "Lock",  #164 (line in Coconut source)
    "newLock",  #165 (line in Coconut source)
    "withLock",  #166 (line in Coconut source)
    "withLockTry",  #167 (line in Coconut source)
    "Var",  #168 (line in Coconut source)
    "newVar",  #169 (line in Coconut source)
    "readVar",  #170 (line in Coconut source)
    "modifyVar",  #171 (line in Coconut source)
    "modifyVar_",  #172 (line in Coconut source)
    "withVar",  #173 (line in Coconut source)
    "writeVar",  #174 (line in Coconut source)
    "writeVar_",  #175 (line in Coconut source)
    "Barrier",  #176 (line in Coconut source)
    "newBarrier",  #177 (line in Coconut source)
    "signalBarrier",  #178 (line in Coconut source)
    "waitBarrier",  #179 (line in Coconut source)
    "waitBarrierMaybe"]  #180 (line in Coconut source)
__all__.extend(_Concurrent.__all__)  # NOQA (re-exported; pyright reads this form)  #182 (line in Coconut source)
