#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8a22a1bd

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_katip.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Katip and Control.Monad.Newtype. The expected lines are from
katip's own tests.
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



import json  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (all of it is tested)  #9 (line in Coconut source)
from prelude import *  # NOQA (all of it is tested)  #9 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.Control.Exception import throwIO  #11 (line in Coconut source)
from prelude.Control.Monad.Except import catchError  #12 (line in Coconut source)
from prelude.Control.Monad.Except import ExceptT  #12 (line in Coconut source)
from prelude.Control.Monad.Except import runExceptT  #12 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #12 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #13 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import withRunInIO  #14 (line in Coconut source)
from prelude.Control.Monad.Catch import catch  #15 (line in Coconut source)
from prelude.Control.Monad.Morph import hoist  #16 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #17 (line in Coconut source)
from prelude.Control.Monad.Newtype import TransNewtype  #17 (line in Coconut source)
from prelude.Control.Monad.Reader import ask  #18 (line in Coconut source)
from prelude.Control.Monad.Reader import asks  #18 (line in Coconut source)
from prelude.Control.Monad.Reader import local  #18 (line in Coconut source)
from prelude.Control.Monad.Reader import ReaderT  #18 (line in Coconut source)
from prelude.Control.Monad.Reader import runReaderT  #18 (line in Coconut source)
from prelude.Control.Monad.State import evalStateT  #19 (line in Coconut source)
from prelude.Control.Monad.State import get  #19 (line in Coconut source)
from prelude.Control.Monad.State import modify  #19 (line in Coconut source)
from prelude.Control.Monad.State import runState  #19 (line in Coconut source)
from prelude.Control.Monad.State import runStateT  #19 (line in Coconut source)
from prelude.Control.Monad.State import State  #19 (line in Coconut source)
from prelude.Control.Monad.State import StateT  #19 (line in Coconut source)
from prelude.Data.Aeson import fromJSON  #22 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  #22 (line in Coconut source)
from prelude.Data.Aeson import Success  #22 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #22 (line in Coconut source)
from prelude.Data.Aeson import Value  #22 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #23 (line in Coconut source)
from prelude.Data.IORef import newIORef  #23 (line in Coconut source)
from prelude.Data.IORef import readIORef  #23 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #24 (line in Coconut source)
from prelude.Data.Time import UTCTime  #24 (line in Coconut source)
from prelude.Data.Time import timeOfDayToTime  #24 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #24 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Katip")  # NOQA (all of it is tested)  #25 (line in Coconut source)
from prelude.Katip import *  # NOQA (all of it is tested)  #25 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #25 (line in Coconut source)
from prelude.Katip.Core import equivalentPayloadSelection  #26 (line in Coconut source)
from prelude.Katip.Core import locationToString  #26 (line in Coconut source)
from prelude.Katip.Core import ScribeSettings  #26 (line in Coconut source)
from prelude.Katip.Core import toObject  #26 (line in Coconut source)
from prelude.Katip.Format.Time import formatAsIso8601  #32 (line in Coconut source)
from prelude.Katip.Format.Time import formatAsLogTime  #32 (line in Coconut source)
from prelude.Katip.Monadic import askLoggerIO  #33 (line in Coconut source)
from prelude.Katip.Monadic import NoLoggingT  #33 (line in Coconut source)
from prelude.Katip.Monadic import runNoLoggingT  #33 (line in Coconut source)
from prelude.System.IO import hClose  #34 (line in Coconut source)
from prelude.System.IO import openFile  #34 (line in Coconut source)
from prelude.System.IO import WriteMode  #34 (line in Coconut source)
from prelude.tests.helpers import raised  #35 (line in Coconut source)


# Newtypes of monads:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #41 (line in Coconut source)
if TYPE_CHECKING:  #41 (line in Coconut source)
    class _coconut_data_fields_App(_coconut.typing.Tuple['ReaderT[str, IO, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #41 (line in Coconut source)
        __match_args__ = ('unApp',)  #41 (line in Coconut source)
        def __new__(cls, unApp: 'ReaderT[str, IO, _coconut_typevar_A_0]'):  #41 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def unApp(self) -> 'ReaderT[str, IO, _coconut_typevar_A_0]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    class _coconut_data_fields_App(_coconut.NamedTuple("App", [("unApp", 'ReaderT[str, IO, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #41 (line in Coconut source)
        __slots__ = ()  #41 (line in Coconut source)
class App(_coconut_data_fields_App[_coconut_typevar_A_0], MonadNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('unApp',)  #41 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #41 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #41 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        unApp: ReaderT[str, IO, _coconut_typevar_A_0]  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unApp,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #41 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #41 (line in Coconut source)
        __iter_getitem__ = None  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unApp',))  #41 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def runApp(m: T.Any, env: str) -> T.Any:  #44 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runReaderT(App.resolve(m).unApp, env))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runApp)  #44 (line in Coconut source)


@do  #47 (line in Coconut source)
@_coconut_lazy_annotated  #48 (line in Coconut source)
async def greeting(name: str) -> App[str]:  #48 (line in Coconut source)
    hello = await ask  #49 (line in Coconut source)
    louder = await local((_coconut_complex_partial(_coconut.operator.add, {1: "!"}, 2, ())), asks(len))  #50 (line in Coconut source)
    same = await liftIO(IO(lambda: name))  #51 (line in Coconut source)
    return pure(f"{hello} {same} {louder}")  #52 (line in Coconut source)



def test_newtype_reader() -> None:  #55 (line in Coconut source)
    # (the block starts with ask, but it's an App)
    assert (isinstance)(greeting("Ada"), App)  #57 (line in Coconut source)
    assert runApp(greeting("Ada"), "Hi") == "Hi Ada 3"  #58 (line in Coconut source)
    assert runApp(fmap(len, greeting("Ada")), "Hi") == 8  #59 (line in Coconut source)
    assert runApp(pure(3), "") == 3  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_newtype_reader)  #55 (line in Coconut source)


def test_newtype_exceptions() -> None:  #63 (line in Coconut source)
    failing: App[str] = App(liftIO(throwIO(ValueError("no"))))  #64 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def _coconut_lambda_0(e: ValueError):  #65 (line in Coconut source)
        return _coconut_tail_call_of(asks)(lambda env: f"{env}: {e}")  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"ValueError": lambda: ValueError})  #65 (line in Coconut source)



    handled = (catch)(failing, (_coconut_lambda_0))  #65 (line in Coconut source)
    assert runApp(handled, "caught") == "caught: no"  #66 (line in Coconut source)
    assert (isinstance)(raised(lambda: runApp(failing, "")), ValueError)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_newtype_exceptions)  #63 (line in Coconut source)


def test_newtype_unlift() -> None:  #70 (line in Coconut source)
    assert runApp(withRunInIO(lambda run: fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), run(App.over(asks(len))))), "abc") == 6  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_newtype_unlift)  #70 (line in Coconut source)


def test_newtype_stack_safety() -> None:  #74 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def countdown(n: int) -> App[int]:  #75 (line in Coconut source)
        if n == 0:  #76 (line in Coconut source)
            return _coconut_tail_call_of(App.resolve)(pure(0))  #76 (line in Coconut source)
        return _coconut_tail_call_of((bind))(App.over(ask), (lambda _: countdown(n - 1)))  #76 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(countdown, None, lambda: {"int": lambda: int, "App": lambda: App})  #75 (line in Coconut source)


    assert runApp(countdown(20000), "") == 0  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_newtype_stack_safety)  #74 (line in Coconut source)


def test_newtype_wrong_monad() -> None:  #81 (line in Coconut source)
    wrong: T.Any = App(T.cast(T.Any, IO(lambda: 3)))  #82 (line in Coconut source)
    assert "expected an action of ReaderT" in str(raised(lambda: runApp(wrong, "")))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_newtype_wrong_monad)  #81 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #86 (line in Coconut source)
if TYPE_CHECKING:  #86 (line in Coconut source)
    class _coconut_data_fields_Eval(_coconut.typing.Tuple['StateT[int, ExceptT[str, IO, T.Any], _coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #86 (line in Coconut source)
        __match_args__ = ('unEval',)  #86 (line in Coconut source)
        def __new__(cls, unEval: 'StateT[int, ExceptT[str, IO, T.Any], _coconut_typevar_A_1]'):  #86 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #86 (line in Coconut source)
        @_coconut.property  #86 (line in Coconut source)
        def unEval(self) -> 'StateT[int, ExceptT[str, IO, T.Any], _coconut_typevar_A_1]':  #86 (line in Coconut source)
            raise _coconut.NotImplementedError()  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    class _coconut_data_fields_Eval(_coconut.NamedTuple("Eval", [("unEval", 'StateT[int, ExceptT[str, IO, T.Any], _coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #86 (line in Coconut source)
        __slots__ = ()  #86 (line in Coconut source)
class Eval(_coconut_data_fields_Eval[_coconut_typevar_A_1], MonadNewtype[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('unEval',)  #86 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #86 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #86 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        unEval: StateT[int, ExceptT[str, IO, T.Any], _coconut_typevar_A_1]  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unEval,) = _coconut.data_field_getters(1)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #86 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #86 (line in Coconut source)
        __iter_getitem__ = None  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unEval',))  #86 (line in Coconut source)


@do  #89 (line in Coconut source)
@_coconut_lazy_annotated  #90 (line in Coconut source)
async def spend(n: int) -> Eval[int]:  #90 (line in Coconut source)
    await modify((_coconut_complex_partial(_coconut_minus, {1: n}, 2, ())))  #91 (line in Coconut source)
    left = await get  #92 (line in Coconut source)
    if left < 0:  #93 (line in Coconut source)
        await throwError("out of fuel")  #94 (line in Coconut source)
    return pure(left)  #95 (line in Coconut source)



@_coconut_tco  #98 (line in Coconut source)
def _run_eval(m: T.Any, fuel: int) -> T.Any:  #98 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #98 (line in Coconut source)
        runExceptT(runStateT(Eval.resolve(m).unEval, fuel)))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_eval)  #98 (line in Coconut source)


def test_newtype_of_a_stack() -> None:  #103 (line in Coconut source)
    assert _run_eval((seqM)(spend(2), spend(3)), 10) == Right((5, 5))  #104 (line in Coconut source)
    assert _run_eval((seqM)(spend(2), spend(9)), 10) == Left("out of fuel")  #105 (line in Coconut source)
    # (the state is inside, so it goes back to what it was)
    assert _run_eval((seqM)(spend(2), catchError(spend(9), lambda _: pure(-1))), 10) == Right(  #107 (line in Coconut source)
        (-1, 8))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_newtype_of_a_stack)  #103 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #112 (line in Coconut source)
if TYPE_CHECKING:  #112 (line in Coconut source)
    class _coconut_data_fields_Search(_coconut.typing.Tuple['T.List[_coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #112 (line in Coconut source)
        __match_args__ = ('found',)  #112 (line in Coconut source)
        def __new__(cls, found: 'T.List[_coconut_typevar_A_2]'):  #112 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #112 (line in Coconut source)
        @_coconut.property  #112 (line in Coconut source)
        def found(self) -> 'T.List[_coconut_typevar_A_2]':  #112 (line in Coconut source)
            raise _coconut.NotImplementedError()  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    class _coconut_data_fields_Search(_coconut.NamedTuple("Search", [("found", 'T.List[_coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #112 (line in Coconut source)
        __slots__ = ()  #112 (line in Coconut source)
class Search(_coconut_data_fields_Search[_coconut_typevar_A_2], MonadNewtype[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ('found',)  #112 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #112 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #112 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        found: T.List[_coconut_typevar_A_2]  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #112 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (found,) = _coconut.data_field_getters(1)  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #112 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #112 (line in Coconut source)
        __iter_getitem__ = None  #112 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('found',))  #112 (line in Coconut source)


def test_newtype_alternative() -> None:  #115 (line in Coconut source)
    both = (bind)(Search([1, 2]), (lambda x: Search([x, x * 10])))  #116 (line in Coconut source)
    assert both.found == [1, 10, 2, 20]  #117 (line in Coconut source)
    assert ((alt)(Search([1,]), Search([3,]))).found == [1, 3]  #118 (line in Coconut source)
    assert Search.resolve(empty).found == []  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_newtype_alternative)  #115 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #122 (line in Coconut source)
if TYPE_CHECKING:  #122 (line in Coconut source)
    class _coconut_data_fields_Counter(_coconut.typing.Tuple['State[int, _coconut_typevar_A_3]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #122 (line in Coconut source)
        __match_args__ = ('run',)  #122 (line in Coconut source)
        def __new__(cls, run: 'State[int, _coconut_typevar_A_3]'):  #122 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #122 (line in Coconut source)
        @_coconut.property  #122 (line in Coconut source)
        def run(self) -> 'State[int, _coconut_typevar_A_3]':  #122 (line in Coconut source)
            raise _coconut.NotImplementedError()  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    class _coconut_data_fields_Counter(_coconut.NamedTuple("Counter", [("run", 'State[int, _coconut_typevar_A_3]')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #122 (line in Coconut source)
        __slots__ = ()  #122 (line in Coconut source)
class Counter(_coconut_data_fields_Counter[_coconut_typevar_A_3], MonadNewtype[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #122 (line in Coconut source)
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('run',)  #122 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #122 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #122 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        run: State[int, _coconut_typevar_A_3]  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #122 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #122 (line in Coconut source)
        __iter_getitem__ = None  #122 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #122 (line in Coconut source)


def test_newtype_pure_state() -> None:  #125 (line in Coconut source)
    @do  #126 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Counter": lambda: not TYPE_CHECKING and Counter, "int": lambda: not TYPE_CHECKING and int})  #127 (line in Coconut source)
    async def tick() -> Counter[int]:  #127 (line in Coconut source)
        n = await get  #128 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #129 (line in Coconut source)
        return pure(n)  #130 (line in Coconut source)


    assert runState(((seqM)(tick(), tick())).run, 3) == (4, 5)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_newtype_pure_state)  #125 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #135 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #135 (line in Coconut source)
if TYPE_CHECKING:  #135 (line in Coconut source)
    class _coconut_data_fields_Supply(_coconut.typing.Tuple['StateT[int, _coconut_typevar_M_0, _coconut_typevar_A_4]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_4]):  #135 (line in Coconut source)
        __match_args__ = ('unSupply',)  #135 (line in Coconut source)
        def __new__(cls, unSupply: 'StateT[int, _coconut_typevar_M_0, _coconut_typevar_A_4]'):  #135 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #135 (line in Coconut source)
        @_coconut.property  #135 (line in Coconut source)
        def unSupply(self) -> 'StateT[int, _coconut_typevar_M_0, _coconut_typevar_A_4]':  #135 (line in Coconut source)
            raise _coconut.NotImplementedError()  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    class _coconut_data_fields_Supply(_coconut.NamedTuple("Supply", [("unSupply", 'StateT[int, _coconut_typevar_M_0, _coconut_typevar_A_4]')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_4]):  #135 (line in Coconut source)
        __slots__ = ()  #135 (line in Coconut source)
class Supply(_coconut_data_fields_Supply[_coconut_typevar_M_0, _coconut_typevar_A_4], TransNewtype[_coconut_typevar_A_4], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_4]):  #135 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('unSupply',)  #135 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #135 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #135 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        unSupply: StateT[int, _coconut_typevar_M_0, _coconut_typevar_A_4]  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unSupply,) = _coconut.data_field_getters(1)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #135 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #135 (line in Coconut source)
        __iter_getitem__ = None  #135 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unSupply',))  #135 (line in Coconut source)

fresh: T.Any = Supply(StateT(lambda n: pure((n, n + 1))))  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)


def test_newtype_transformer() -> None:  #140 (line in Coconut source)
    @do  #141 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Supply": lambda: not TYPE_CHECKING and Supply, "T": lambda: not TYPE_CHECKING and T, "str": lambda: not TYPE_CHECKING and str})  #142 (line in Coconut source)
    async def names() -> Supply[T.Any, str]:  #142 (line in Coconut source)
        a = await fresh  #143 (line in Coconut source)
        b = await fresh  #144 (line in Coconut source)
        # (which are the ReaderT's)
        prefix = await ask  #146 (line in Coconut source)
        prime = await local((_coconut_complex_partial(_coconut.operator.add, {1: "'"}, 2, ())), ask)  #147 (line in Coconut source)
        c = await local((_coconut_complex_partial(_coconut.operator.add, {1: "'"}, 2, ())), fresh)  #148 (line in Coconut source)
        return pure(f"{prefix}{a} {prime}{b} {c}")  #149 (line in Coconut source)


    supply = names()  #151 (line in Coconut source)
    assert unIO(runReaderT(runStateT(supply.unSupply, 7), "v")) == ("v7 v'8 9", 10)  #152 (line in Coconut source)
    hoisted: T.Any = hoist(lambda m: runReaderT(m, "w"), supply)  #153 (line in Coconut source)
    assert unIO(evalStateT(hoisted.unSupply, 0)) == "w0 w'1 2"  #154 (line in Coconut source)


# Katip:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_newtype_transformer)  #140 (line in Coconut source)


class Dummy(_coconut.NamedTuple("Dummy", [("note", 'str')])):  #160 (line in Coconut source)
    __slots__ = ()  #160 (line in Coconut source)
    _coconut_is_data = True  #160 (line in Coconut source)
    __match_args__ = ('note',)  #160 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #160 (line in Coconut source)
    def __eq__(self, other):  #160 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #160 (line in Coconut source)
    def __hash__(self):  #160 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #160 (line in Coconut source)
    if not TYPE_CHECKING:  #160 (line in Coconut source)
        note: str  #160 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #160 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #160 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #160 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #160 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #160 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (note,) = _coconut.data_field_getters(1)  #160 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #160 (line in Coconut source)

    @_coconut_tco  #161 (line in Coconut source)
    def __toJSON__(self) -> Value:  #161 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)({"note": {"deep": self.note}})  #161 (line in Coconut source)


    @_coconut_tco  #163 (line in Coconut source)
    def __payloadKeys__(self, _: Verbosity) -> PayloadSelection:  #163 (line in Coconut source)
        return _coconut_tail_call_of(AllKeys)()  #163 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('note',))  #163 (line in Coconut source)

when_ = UTCTime(fromGregorian(2016, 6, 12), timeOfDayToTime(TimeOfDay(12, 34, 56)))  #166 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def item(payload: T.Any=Dummy("some note"), **changes: T.Any) -> Item[T.Any]:  #169 (line in Coconut source)
    return _coconut_tail_call_of(Item(  #169 (line in Coconut source)
        Namespace(["app",]),  #170 (line in Coconut source)
        "production",  #171 (line in Coconut source)
        InfoS(),  #172 (line in Coconut source)
        "1337",  #173 (line in Coconut source)
        "example",  #174 (line in Coconut source)
        7331,  #175 (line in Coconut source)
        payload,  #176 (line in Coconut source)
        "message",  #177 (line in Coconut source)
        when_,  #178 (line in Coconut source)
        Namespace(["foo",])  #179 (line in Coconut source)
        )._replace)(**changes)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(item)  #169 (line in Coconut source)


line = "[2016-06-12 12:34:56][foo][Info][example][PID 7331][ThreadId 1337]"  #183 (line in Coconut source)


def test_bracket_format() -> None:  #186 (line in Coconut source)
    shown = _coconut_partial(bracketFormat, False, V3())  #187 (line in Coconut source)
    loc = Loc("path/Some/Module.hs", "main", "Some.Module", (30, 1), (31, 10))  #188 (line in Coconut source)
    everything = {  #189 (line in Coconut source)
        "text": "text", "num": 1, "float": 5.5, "zero": 0.0, "list": ["a", "b"],  #190 (line in Coconut source)
        "sub": {"note": {"deep": "some note"}}, "none": None, "yes": True}  #191 (line in Coconut source)
    cases: T.List[(_coconut.typing.Tuple[Item[T.Any], str])] = [  #193 (line in Coconut source)
        (item(), line + "[note.deep:some note] message"), (  #194 (line in Coconut source)
            item(itemSeverity=EmergencyS()),  #196 (line in Coconut source)
            line.replace("Info", "Emergency") + "[note.deep:some note] message"),  #197 (line in Coconut source)
        (item((), itemNamespace=Namespace()), line.replace("foo", "") + " message"), (  #199 (line in Coconut source)
            item((), itemNamespace=Namespace(["foo", "bar"])),  #201 (line in Coconut source)
            line.replace("foo", "foo.bar") + " message"), (  #202 (line in Coconut source)
            item((), itemLoc=Just(loc)),  #205 (line in Coconut source)
            line + "[main:Some.Module path/Some/Module.hs:30:1] message"), (  #206 (line in Coconut source)
            item(everything),  #209 (line in Coconut source)
            line + "[text:text][num:1][float:5.5][zero:0][list.0:a][list.1:b]"  #210 (line in Coconut source)
            + "[sub.note.deep:some note][none:null][yes:True] message")]  #211 (line in Coconut source)
    assert [shown(x) for x, _ in cases] == [text for _, text in cases]  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bracket_format)  #186 (line in Coconut source)


def test_colors() -> None:  #217 (line in Coconut source)
    def severity(s: Severity) -> str:  #218 (line in Coconut source)
        return bracketFormat(  #218 (line in Coconut source)
            True, V0(), item((), itemSeverity=s)  #219 (line in Coconut source)
            ).split("][")[2]  #220 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(severity, None, lambda: {"Severity": lambda: Severity, "str": lambda: str})  #218 (line in Coconut source)


    assert severity(InfoS()) == "Info"  #222 (line in Coconut source)
    assert severity(WarningS()) == "\x1b[33mWarning\x1b[0m"  #223 (line in Coconut source)
    assert severity(AlertS()) == "\x1b[31mAlert\x1b[0m"  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_colors)  #217 (line in Coconut source)


def test_item_json() -> None:  #227 (line in Coconut source)
    shown = json.loads(jsonFormat(False, V3(), item()))  #228 (line in Coconut source)
    assert shown == {  #229 (line in Coconut source)
        "app": ["app",],  #230 (line in Coconut source)
        "env": "production",  #231 (line in Coconut source)
        "sev": "Info",  #232 (line in Coconut source)
        "thread": "1337",  #233 (line in Coconut source)
        "host": "example",  #234 (line in Coconut source)
        "pid": "7331", "data": {"note": {"deep": "some note"}}, "msg": "message",  #235 (line in Coconut source)
        "at": "2016-06-12T12:34:56Z", "ns": ["foo",], "loc": None}  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_item_json)  #227 (line in Coconut source)


def test_item_json_round_trip() -> None:  #240 (line in Coconut source)
    loc = Loc("a.py", "main", "a", (3, 1), (3, 1))  #241 (line in Coconut source)
    items = [item({"x": 1}), item({}, itemLoc=Just(loc), itemSeverity=AlertS())]  #242 (line in Coconut source)
    assert [fromJSON(Item[T.Dict[str, int]], toJSON(x)) for x in items] == [  #243 (line in Coconut source)
        Success(x) for x in items]  #244 (line in Coconut source)
    assert parseJSON(Item[T.Any], toJSON({"pid": "x"})) == Left("Invalid ProcessID")  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_item_json_round_trip)  #240 (line in Coconut source)


def test_severities() -> None:  #249 (line in Coconut source)
    every = enumFromTo(DebugS(), EmergencyS())  #250 (line in Coconut source)
    assert [textToSeverity(renderSeverity(s)) for s in every] == [Just(s) for s in every]  #251 (line in Coconut source)
    assert textToSeverity("INFO") == Just(InfoS())  #252 (line in Coconut source)
    assert textToSeverity("info2") == nothing  #253 (line in Coconut source)
    assert [parseJSON(Severity, toJSON(s)) for s in every] == [Right(s) for s in every]  #254 (line in Coconut source)
    assert [parseJSON(Verbosity, toJSON(v)) for v in enumFromTo(V0(), V3())] == [  #255 (line in Coconut source)
        Right(v) for v in enumFromTo(V0(), V3())]  #256 (line in Coconut source)
    assert DebugS() < InfoS() < EmergencyS()  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_severities)  #249 (line in Coconut source)


def test_times() -> None:  #261 (line in Coconut source)
    assert formatAsLogTime(when_) == "2016-06-12 12:34:56"  #262 (line in Coconut source)
    assert formatAsIso8601(when_) == "2016-06-12T12:34:56Z"  #263 (line in Coconut source)
    exact = UTCTime(  #264 (line in Coconut source)
        when_.utctDay, when_.utctDayTime + timeOfDayToTime(TimeOfDay(0, 0, 0)) + 0.25)  #265 (line in Coconut source)
    assert formatAsIso8601(exact) == "2016-06-12T12:34:56.25Z"  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_times)  #261 (line in Coconut source)


def test_namespaces() -> None:  #270 (line in Coconut source)
    assert namespace("a") == Namespace(["a",]) == namespace(["a",])  #271 (line in Coconut source)
    assert (mappend)(Namespace(["a",]), namespace(["b", "c"])) == Namespace(["a", "b", "c"])  #272 (line in Coconut source)
    assert read(show(Namespace(["a",])), Namespace) == Namespace(["a",])  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_namespaces)  #270 (line in Coconut source)


def test_payloads() -> None:  #276 (line in Coconut source)
    @T.final  #277 (line in Coconut source)
    class Quiet():  #278 (line in Coconut source)
        @_coconut_tco  #279 (line in Coconut source)
        def __toJSON__(self) -> Value:  #279 (line in Coconut source)
            return _coconut_tail_call_of(toJSON)({"id": 1, "body": "long"})  #279 (line in Coconut source)


        @_coconut_tco  #281 (line in Coconut source)
        def __payloadKeys__(self, verb: Verbosity) -> PayloadSelection:  #281 (line in Coconut source)
            if verb >= V2():  #282 (line in Coconut source)
                return _coconut_tail_call_of(AllKeys)()  #282 (line in Coconut source)
            return _coconut_tail_call_of(SomeKeys)(["id",])  #282 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"Value": lambda: Value, "Verbosity": lambda: Verbosity, "PayloadSelection": lambda: PayloadSelection})  #282 (line in Coconut source)

    assert [set(payloadObject(v, Quiet())) for v in enumFromTo(V0(), V2())] == [  #284 (line in Coconut source)
        {"id"}, {"id"}, {"id", "body"}]  #285 (line in Coconut source)
    both = (mappend)(sl("a", 1), sl("b", [2,]))  #287 (line in Coconut source)
    assert payloadObject(V1(), both) == {"a": toJSON(1), "b": toJSON([2,])}  #288 (line in Coconut source)
    assert payloadObject(V0(), both) == {}  #289 (line in Coconut source)
    assert payloadObject(V3(), ()) == {}  #290 (line in Coconut source)
    assert "LogItem" in str(raised(lambda: payloadObject(V3(), 5)))  #291 (line in Coconut source)
    assert toObject([1, 2]) == {}  #292 (line in Coconut source)
    selections = [SomeKeys(["a",]), SomeKeys(["b",]), AllKeys(), mempty]  #293 (line in Coconut source)
    assert (equivalentPayloadSelection)(mconcat(selections[:2]), SomeKeys(["b", "a"]))  #294 (line in Coconut source)
    assert mconcat(selections) == AllKeys()  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_payloads)  #276 (line in Coconut source)


@do  #298 (line in Coconut source)
@_coconut_lazy_annotated  #299 (line in Coconut source)
async def _recording(permit: T.Any=_coconut_partial(permitItem, DebugS())) -> IO[(_coconut.typing.Tuple[T.Any, Scribe])]:  #299 (line in Coconut source)
    seen = await newIORef([])  #300 (line in Coconut source)
    return pure((  #301 (line in Coconut source)
        seen,  #302 (line in Coconut source)
        Scribe(  #303 (line in Coconut source)
            lambda x: modifyIORef(seen, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ()))),  #304 (line in Coconut source)
            modifyIORef(seen, (_coconut_complex_partial(_coconut.operator.add, {1: ["closed",]}, 2, ()))),  #305 (line in Coconut source)
            permit)))  #306 (line in Coconut source)



def _logged(  #311 (line in Coconut source)
    m: T.Any,  #312 (line in Coconut source)
    context: T.Any=(),  #313 (line in Coconut source)
    permit: T.Any=_coconut_partial(permitItem, DebugS())  #314 (line in Coconut source)
    ) -> T.List[T.Any]:  #315 (line in Coconut source)
    """What a KatipContextT logs."""  #316 (line in Coconut source)

    @do  #318 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #319 (line in Coconut source)
    async def run() -> IO[T.List[T.Any]]:  #319 (line in Coconut source)
        seen, scribe = await _recording(permit)  #320 (line in Coconut source)
        env = await initLogEnv("app", "test")  #321 (line in Coconut source)
        env2 = await registerScribe("seen", scribe, defaultScribeSettings, env)  #322 (line in Coconut source)
        await runKatipContextT(env2, context, "main", m)  #323 (line in Coconut source)
        env3 = await closeScribes(env2)  #324 (line in Coconut source)
        # (which has nowhere to go)
        await runKatipContextT(env3, (), "late", m)  #326 (line in Coconut source)
        return readIORef(seen)  #327 (line in Coconut source)


    *items, last = unIO(run())  #329 (line in Coconut source)
    assert last == "closed", TYPE_CHECKING or _coconut_assert_msg('last == "closed"', 'last', last)  #330 (line in Coconut source)
    return items  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logged)  #311 (line in Coconut source)


def test_context() -> None:  #334 (line in Coconut source)
    @do  #335 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"KatipContextT": lambda: not TYPE_CHECKING and KatipContextT, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #336 (line in Coconut source)
    async def main_() -> KatipContextT[IO, Unit]:  #336 (line in Coconut source)
        await logFM(InfoS(), "one")  #337 (line in Coconut source)
        await katipAddNamespace(  #338 (line in Coconut source)
            "db", katipAddContext(sl("table", "users"), logFM(DebugS(), "two")))  #339 (line in Coconut source)
        await katipNoLogging(logFM(ErrorS(), "none"))  #341 (line in Coconut source)
        await katipAddContext({"v": 4}, logLocM(WarningS(), "three"))  #342 (line in Coconut source)
        return logMsg("other", InfoS(), "four")  #343 (line in Coconut source)


    one, two, three, four = _logged(main_(), sl("v", 3))  #345 (line in Coconut source)
    assert [x.itemMessage for x in (one, two, three, four)] == [  #346 (line in Coconut source)
        "one", "two", "three", "four"]  #347 (line in Coconut source)
    assert [x.itemNamespace.unNamespace for x in (one, two, three, four)] == [  #349 (line in Coconut source)
        ("app", "main"), ("app", "main", "db"), ("app", "main"), ("app", "other")]  #350 (line in Coconut source)
    assert [payloadObject(V3(), x.itemPayload) for x in (one, two, three, four)] == [  #352 (line in Coconut source)
        {"v": toJSON(3)},  #353 (line in Coconut source)
        {"v": toJSON(3), "table": toJSON("users")},  #354 (line in Coconut source)
        # (later context replaces what was there)
        {"v": toJSON(4)}, {}]  #356 (line in Coconut source)
    assert payloadObject(V0(), two.itemPayload) == {}  #359 (line in Coconut source)
    assert one.itemApp == Namespace(["app",]) and one.itemEnv == "test"  #360 (line in Coconut source)
    assert one.itemLoc == nothing, TYPE_CHECKING or _coconut_assert_msg('one.itemLoc == nothing', 'one.itemLoc', one.itemLoc, 'nothing', nothing)  #361 (line in Coconut source)
    where_ = locationToString(three.itemLoc.x)  #362 (line in Coconut source)
    assert "test_katip." in where_ and "main:" in where_  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_context)  #334 (line in Coconut source)


def test_permit() -> None:  #366 (line in Coconut source)
    logs = (seqM)(logFM(DebugS(), "low"), logFM(ErrorS(), "high"))  #367 (line in Coconut source)
    assert [x.itemMessage for x in _logged(logs, permit=_coconut_partial(permitItem, InfoS()))] == [  #368 (line in Coconut source)
        "high",]  #369 (line in Coconut source)
    odd: PermitFunc = lambda x: IO.__pure__(len(x.itemMessage) % 2 == 1)  #371 (line in Coconut source)
    assert ([  #372 (line in Coconut source)
            x.itemMessage  #374 (line in Coconut source)
            for x in _logged(logs, permit=(permitAND)(_coconut_partial(permitItem, InfoS()), odd))]  #375 (line in Coconut source)
        == [])  #377 (line in Coconut source)
    assert ([  #379 (line in Coconut source)
            x.itemMessage  #381 (line in Coconut source)
            for x in _logged(logs, permit=(permitOR)(_coconut_partial(permitItem, InfoS()), odd))]  #382 (line in Coconut source)
        == ["low", "high"])  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_permit)  #366 (line in Coconut source)


def test_logging_exceptions() -> None:  #388 (line in Coconut source)
    failing = logExceptionM(  #389 (line in Coconut source)
        KatipContextT.over(liftIO(throwIO(ValueError("no")))), ErrorS())  #390 (line in Coconut source)
    @_coconut_tco  #392 (line in Coconut source)
    def _coconut_lambda_1(_: ValueError):  #392 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #392 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"ValueError": lambda: ValueError})  #392 (line in Coconut source)



    found, = _logged((catch)(failing, (_coconut_lambda_1)))  #392 (line in Coconut source)
    assert found.itemSeverity == ErrorS()  #393 (line in Coconut source)
    assert found.itemMessage.startswith("An exception has occurred: ")  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logging_exceptions)  #388 (line in Coconut source)


def test_in_transformers() -> None:  #397 (line in Coconut source)
    @do  #398 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"StateT": lambda: not TYPE_CHECKING and StateT, "int": lambda: not TYPE_CHECKING and int, "KatipContextT": lambda: not TYPE_CHECKING and KatipContextT, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #399 (line in Coconut source)
    async def counting() -> StateT[int, KatipContextT[IO, T.Any], int]:  #399 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #400 (line in Coconut source)
        await katipAddNamespace("inner", (seqM)(logFM(InfoS(), "counted"), modify((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))))  #401 (line in Coconut source)
        total = await get  #402 (line in Coconut source)
        return pure(total)  #403 (line in Coconut source)


    result, = _logged((bind)(evalStateT(counting(), 1), (lambda n: logFM(InfoS(), str(n)))))[1:]  #405 (line in Coconut source)
    assert result.itemMessage == "4", TYPE_CHECKING or _coconut_assert_msg('result.itemMessage == "4"', 'result.itemMessage', result.itemMessage)  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_in_transformers)  #397 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #409 (line in Coconut source)
if TYPE_CHECKING:  #409 (line in Coconut source)
    class _coconut_data_fields_Service(_coconut.typing.Tuple['KatipContextT[IO, _coconut_typevar_A_5]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5]):  #409 (line in Coconut source)
        __match_args__ = ('unService',)  #409 (line in Coconut source)
        def __new__(cls, unService: 'KatipContextT[IO, _coconut_typevar_A_5]'):  #409 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #409 (line in Coconut source)
        @_coconut.property  #409 (line in Coconut source)
        def unService(self) -> 'KatipContextT[IO, _coconut_typevar_A_5]':  #409 (line in Coconut source)
            raise _coconut.NotImplementedError()  #409 (line in Coconut source)
else:  #409 (line in Coconut source)
    class _coconut_data_fields_Service(_coconut.NamedTuple("Service", [("unService", 'KatipContextT[IO, _coconut_typevar_A_5]')]), _coconut.typing.Generic[_coconut_typevar_A_5]):  #409 (line in Coconut source)
        __slots__ = ()  #409 (line in Coconut source)
class Service(_coconut_data_fields_Service[_coconut_typevar_A_5], MonadNewtype[_coconut_typevar_A_5], _coconut.typing.Generic[_coconut_typevar_A_5]):  #409 (line in Coconut source)
    __slots__ = ()  #409 (line in Coconut source)
    _coconut_is_data = True  #409 (line in Coconut source)
    __match_args__ = ('unService',)  #409 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #409 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #409 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #409 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #409 (line in Coconut source)
    def __eq__(self, other):  #409 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #409 (line in Coconut source)
    def __hash__(self):  #409 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #409 (line in Coconut source)
    if not TYPE_CHECKING:  #409 (line in Coconut source)
        unService: KatipContextT[IO, _coconut_typevar_A_5]  #409 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #409 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #409 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #409 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #409 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #409 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #409 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unService,) = _coconut.data_field_getters(1)  #409 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #409 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #409 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #409 (line in Coconut source)
        __iter_getitem__ = None  #409 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unService',))  #409 (line in Coconut source)


def test_newtype_that_logs() -> None:  #412 (line in Coconut source)
    @do  #413 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Service": lambda: not TYPE_CHECKING and Service, "int": lambda: not TYPE_CHECKING and int})  #414 (line in Coconut source)
    async def work() -> Service[int]:  #414 (line in Coconut source)
        await logFM(InfoS(), "working")  #415 (line in Coconut source)
        await katipAddNamespace("more", logFM(InfoS(), "harder"))  #416 (line in Coconut source)
        return pure(3)  #417 (line in Coconut source)


    logged = _logged(work().unService)  #419 (line in Coconut source)
    assert [x.itemNamespace.unNamespace[1:] for x in logged] == [  #420 (line in Coconut source)
        ("main",), ("main", "more")]  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_newtype_that_logs)  #412 (line in Coconut source)


def test_katip_t() -> None:  #425 (line in Coconut source)
    @do  #426 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #427 (line in Coconut source)
    async def run() -> IO[T.Any]:  #427 (line in Coconut source)
        seen, scribe = await _recording()  #428 (line in Coconut source)
        env = await initLogEnv("app", "test")  #429 (line in Coconut source)
        env2 = await registerScribe("seen", scribe, defaultScribeSettings, env)  #430 (line in Coconut source)
        await runKatipT(  #431 (line in Coconut source)
            env2, (seqM)(logF(sl("k", 1), "here", NoticeS(), "msg"), logKatipItem(item())))  #432 (line in Coconut source)
        # (which logs nothing, but keeps the scribe)
        await runKatipT(unregisterScribe("seen", env2), logMsg("x", ErrorS(), "no"))  #435 (line in Coconut source)
        await runKatipT(clearScribes(env2), logMsg("x", ErrorS(), "no"))  #436 (line in Coconut source)
        env3 = await closeScribe("seen", env2)  #437 (line in Coconut source)
        assert not env3.logEnvScribes  #438 (line in Coconut source)
        return readIORef(seen)  #439 (line in Coconut source)


    first, second, last = unIO(run())  #441 (line in Coconut source)
    assert first.itemMessage == "msg" and second == item() and last == "closed"  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_katip_t)  #425 (line in Coconut source)


def test_ask_logger_io() -> None:  #445 (line in Coconut source)
    logs = (bind)(askLoggerIO, (lambda log: liftIO(log(InfoS(), "from IO"))))  #446 (line in Coconut source)
    found, = _logged(logs, sl("k", 1))  #447 (line in Coconut source)
    assert found.itemMessage == "from IO", TYPE_CHECKING or _coconut_assert_msg('found.itemMessage == "from IO"', 'found.itemMessage', found.itemMessage)  #448 (line in Coconut source)
    assert payloadObject(V1(), found.itemPayload) == {"k": toJSON(1)}  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ask_logger_io)  #445 (line in Coconut source)


def test_no_logging() -> None:  #452 (line in Coconut source)
    @do  #453 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"NoLoggingT": lambda: not TYPE_CHECKING and NoLoggingT, "IO": lambda: not TYPE_CHECKING and IO, "int": lambda: not TYPE_CHECKING and int})  #454 (line in Coconut source)
    async def run() -> NoLoggingT[IO, int]:  #454 (line in Coconut source)
        await logFM(ErrorS(), "nowhere")  #455 (line in Coconut source)
        await katipAddNamespace("x", logMsg("y", ErrorS(), "nowhere"))  #456 (line in Coconut source)
        return pure(3)  #457 (line in Coconut source)


    assert unIO(runNoLoggingT(run())) == 3  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_no_logging)  #452 (line in Coconut source)


def test_scribes_together() -> None:  #462 (line in Coconut source)
    @do  #463 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #464 (line in Coconut source)
    async def run() -> IO[T.Any]:  #464 (line in Coconut source)
        seen1, scribe1 = await _recording(_coconut_partial(permitItem, ErrorS()))  #465 (line in Coconut source)
        seen2, scribe2 = await _recording()  #466 (line in Coconut source)
        env = await initLogEnv("app", "test")  #467 (line in Coconut source)
        both = (mappend)(scribe1, scribe2)  #468 (line in Coconut source)
        env2 = await registerScribe("both", both, ScribeSettings(100), env)  #469 (line in Coconut source)
        await runKatipT(env2, (seqM)(logMsg("", InfoS(), "a"), logMsg("", ErrorS(), "b")))  #470 (line in Coconut source)
        await closeScribes(env2)  #471 (line in Coconut source)
        return (bind)(readIORef(seen1), (lambda xs: fmap(lambda ys: (xs, ys), readIORef(seen2))))  #472 (line in Coconut source)


    xs, ys = unIO(run())  #474 (line in Coconut source)
    assert [x.itemMessage for x in xs[:-1]] == ["b",]  #475 (line in Coconut source)
    assert [y.itemMessage for y in ys[:-1]] == ["a", "b"]  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_scribes_together)  #462 (line in Coconut source)


def test_closing_scribes_that_fail() -> None:  #479 (line in Coconut source)
    @do  #480 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #481 (line in Coconut source)
    async def run() -> IO[T.Any]:  #481 (line in Coconut source)
        seen, scribe = await _recording()  #482 (line in Coconut source)
        env = await initLogEnv("app", "test")  #483 (line in Coconut source)
        closed = await newIORef([])  #484 (line in Coconut source)

        @_coconut_tco  #486 (line in Coconut source)
        def failing(name: str) -> Scribe:  #486 (line in Coconut source)
            return _coconut_tail_call_of(Scribe)(  #486 (line in Coconut source)
                lambda _: throwIO(OSError("full")),  #487 (line in Coconut source)
                (seqM)(modifyIORef(closed, (_coconut_complex_partial(_coconut.operator.add, {1: [name,]}, 2, ()))), throwIO(ValueError(name))))  #488 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(failing, None, lambda: {"str": lambda: str, "Scribe": lambda: Scribe})  #486 (line in Coconut source)


        env2 = await registerScribe("a", failing("a"), defaultScribeSettings, env)  #491 (line in Coconut source)
        env3 = await registerScribe("b", failing("b"), defaultScribeSettings, env2)  #492 (line in Coconut source)
        env4 = await registerScribe("c", scribe, defaultScribeSettings, env3)  #493 (line in Coconut source)
        await runKatipT(env4, logMsg("", InfoS(), "x"))  #494 (line in Coconut source)
        @_coconut_tco  #495 (line in Coconut source)
        def _coconut_lambda_2(e: ValueError):  #495 (line in Coconut source)
            return _coconut_tail_call_of(pure)(e)  #495 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"ValueError": lambda: ValueError})  #495 (line in Coconut source)



        exc = await ((catch)(closeScribes(env4), (_coconut_lambda_2)))  #495 (line in Coconut source)
        names = await readIORef(closed)  #496 (line in Coconut source)
        return (fmap)(lambda xs: (exc, sorted(names), xs[-1]), readIORef(seen))  #497 (line in Coconut source)


    exc, names, last = unIO(run())  #499 (line in Coconut source)
    assert names == ["a", "b"] and last == "closed"  #500 (line in Coconut source)
    assert (isinstance)(exc, ValueError)  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_closing_scribes_that_fail)  #479 (line in Coconut source)


def test_file_scribe(tmp_path: T.Any) -> None:  #504 (line in Coconut source)
    path = str(tmp_path / "log.txt")  #505 (line in Coconut source)

    @do  #507 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #508 (line in Coconut source)
    async def run() -> IO[Unit]:  #508 (line in Coconut source)
        scribe = await mkFileScribe(path, _coconut_partial(permitItem, DebugS()), V3())  #509 (line in Coconut source)
        env = await initLogEnv("katip-test", "test")  #510 (line in Coconut source)
        env2 = await registerScribe("file", scribe, defaultScribeSettings, env)  #511 (line in Coconut source)
        logging = logItem(Dummy("some note"), "test", nothing, InfoS(), "test message")  #512 (line in Coconut source)
        await runKatipT(env2, logging)  #513 (line in Coconut source)
        await closeScribes(env2)  #514 (line in Coconut source)
        # (since nothing reads what's logged after that)
        return runKatipT(env2, logging)  #516 (line in Coconut source)


    unIO(run())  #518 (line in Coconut source)
    with open(path) as file:  #519 (line in Coconut source)
        text = file.read()  #520 (line in Coconut source)
    assert text.count("\n") == 1  #521 (line in Coconut source)
    assert "[katip-test.test][Info][" in text, TYPE_CHECKING or _coconut_assert_msg('"[katip-test.test][Info][" in text', 'text', text)  #522 (line in Coconut source)
    assert text.endswith("[note.deep:some note] test message\n")  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_file_scribe)  #504 (line in Coconut source)


def test_json_scribe(tmp_path: T.Any) -> None:  #526 (line in Coconut source)
    path = str(tmp_path / "log.json")  #527 (line in Coconut source)

    @do  #529 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #530 (line in Coconut source)
    async def run() -> IO[Unit]:  #530 (line in Coconut source)
        handle = await openFile(path, WriteMode())  #531 (line in Coconut source)
        scribe = await mkHandleScribeWithFormatter(  #532 (line in Coconut source)
            jsonFormat, ColorIfTerminal(), handle, _coconut_partial(permitItem, DebugS()), V1())  #533 (line in Coconut source)
        env = await initLogEnv("app", "test")  #535 (line in Coconut source)
        env2 = await registerScribe("json", scribe, defaultScribeSettings, env)  #536 (line in Coconut source)
        await runKatipContextT(  #537 (line in Coconut source)
            env2,  #538 (line in Coconut source)
            {"n": [1, 2]},  #539 (line in Coconut source)
            "ns",  #540 (line in Coconut source)
            (seqM)(logFM(InfoS(), "one"), logFM(ErrorS(), "two")))  #541 (line in Coconut source)
        await closeScribes(env2)  #543 (line in Coconut source)
        return hClose(handle)  #544 (line in Coconut source)


    unIO(run())  #546 (line in Coconut source)
    with open(path) as file:  #547 (line in Coconut source)
        lines = [json.loads(row) for row in file]  #548 (line in Coconut source)
    assert [(row["msg"], row["sev"], row["data"], row["ns"]) for row in lines] == [  #549 (line in Coconut source)
        ("one", "Info", {"n": [1, 2]}, ["app", "ns"]),  #550 (line in Coconut source)
        ("two", "Error", {"n": [1, 2]}, ["app", "ns"])]  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json_scribe)  #526 (line in Coconut source)


def test_each_scribe_gets_every_item() -> None:  #555 (line in Coconut source)
    @do  #556 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #557 (line in Coconut source)
    async def run() -> IO[T.Any]:  #557 (line in Coconut source)
        one, first = await _recording()  #558 (line in Coconut source)
        two, second = await _recording(_coconut_partial(permitItem, ErrorS()))  #559 (line in Coconut source)
        env = await initLogEnv("app", "test")  #560 (line in Coconut source)
        env2 = await registerScribe("one", first, defaultScribeSettings, env)  #561 (line in Coconut source)
        env3 = await registerScribe("two", second, defaultScribeSettings, env2)  #562 (line in Coconut source)
        await runKatipT(env3, logMsg("x", InfoS(), "info"))  #563 (line in Coconut source)
        await runKatipT(env3, logMsg("x", ErrorS(), "error"))  #564 (line in Coconut source)
        await closeScribes(env3)  #565 (line in Coconut source)
        seen = await readIORef(one)  #566 (line in Coconut source)
        seen_too = await readIORef(two)  #567 (line in Coconut source)
        return pure((len(seen), len(seen_too)))  #568 (line in Coconut source)

    # (with the "closed" at the end)

    assert unIO(run()) == (3, 2)  #571 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_each_scribe_gets_every_item)  #555 (line in Coconut source)
