#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4ec43f1a

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Control/Monad/IO/Unlift.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.IO.Unlift (the unliftio-core package): the MonadUnliftIO class,
for the monads whose actions can be turned into IO, which are IO itself, and
ReaderT, IdentityT, and ResourceT over any of them. That's what it takes to
use functions that run your actions for you, such as forkIO or timeout:

    # timeout, for actions with an environment
    def limited(n, action) = withRunInIO(run => timeout(n, run(action)))

The UnliftIO modules have versions of the functions in the base library, async,
and stm that have been through this already.

A transformer with a state, or failures, has no instance, since what happens to
those would be lost: see Control.Monad.Trans.Control for running such actions
anyway.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)
from functools import wraps as _wraps  #19 (line in Coconut source)

from prelude.base.classes import Monadic  #21 (line in Coconut source)
from prelude.base.classes import ByType  #21 (line in Coconut source)
from prelude.base.classes import liftIO  #21 (line in Coconut source)
from prelude.base.classes import noInstance  #21 (line in Coconut source)
from prelude.base.classes import pure  #21 (line in Coconut source)
from prelude.base.instances import defines  #22 (line in Coconut source)
from prelude.base.instances import method  #22 (line in Coconut source)
from prelude.base.io import IO  #23 (line in Coconut source)
from prelude.base.io import asIO  #23 (line in Coconut source)
from prelude.Control.Monad.IO.Class import MonadIO  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.Identity import IdentityT  #25 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import ResourceT  #27 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    _Inner = _coconut.TypeAliasType("_Inner", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[T.Any]]], T.Any]')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _Inner = _coconut_type_alias('_Inner', '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[T.Any]]], T.Any]', _coconut.globals())  #29 (line in Coconut source)



class MonadUnliftIO(T.Protocol):  #32 (line in Coconut source)
    """
    class MonadIO m => MonadUnliftIO m where
        withRunInIO :: ((forall a. m a -> IO a) -> IO b) -> m b
    -- implemented by the static __withRunInIO__ method
    """  #37 (line in Coconut source)
    @staticmethod  #38 (line in Coconut source)
    def __withRunInIO__(inner: _Inner, /) -> T.Any:  #39 (line in Coconut source)
        ...  #39 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #39 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #39 (line in Coconut source)

if TYPE_CHECKING:  #42 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def _with_run_at(inner: _Inner, example: T.Any) -> T.Any:  #42 (line in Coconut source)

        _coconut_case_example_0 = example  #44 (line in Coconut source)
        if (defines)(_coconut_case_example_0, "__withRunInIO__"):  #47 (line in Coconut source)
            return method(_coconut_case_example_0, "__withRunInIO__")(inner)  #48 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #49 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_0):  #49 (line in Coconut source)
            return asIO(inner(asIO))  #49 (line in Coconut source)
        _coconut_case_item_0 = example  #50 (line in Coconut source)
        if _coconut.bool():  #50 (line in Coconut source)
            _coconut_case_example_1 = _coconut_sentinel  #50 (line in Coconut source)
            return method(_coconut_case_example_1, "__controlT__")(  #51 (line in Coconut source)
                lambda run: withRunInIO(lambda run_io: inner(_coconut_base_compose(run, (run_io, 0, False)))))  #52 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #54 (line in Coconut source)
        return noInstance("MonadUnliftIO", _coconut_case_example_2)  #54 (line in Coconut source)


else:  #42 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    @_coconut_match_params('0 inner, example', {"inner": '_Inner', "example": 'T.Any', "return": 'T.Any'})  #42 (line in Coconut source)
    def _with_run_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #42 (line in Coconut source)
        if not _coconut_match_check_0:  #44 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("inner" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("inner")  #44 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #44 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0  #44 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_1  #44 (line in Coconut source)
                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                    _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #44 (line in Coconut source)
                example = _coconut_match_set_name_example  #44 (line in Coconut source)
                if (defines)(example, "__withRunInIO__"):  #47 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__withRunInIO__"))(inner)  #48 (line in Coconut source)
                else:  #47 (line in Coconut source)
                    _coconut_match_check_0 = False  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #49 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("inner" not in _coconut_match_kwargs):  #49 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_args[0]  #49 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], IO):  #49 (line in Coconut source)
                    if not _coconut_match_kwargs:  #49 (line in Coconut source)
                        _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #49 (line in Coconut source)

                return _coconut_tail_call_of(asIO)(inner(asIO))  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("inner" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("inner")  #50 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #50 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_2  #50 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, (ReaderT, IdentityT, ResourceT)):  #50 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #50 (line in Coconut source)
                    if not _coconut_match_kwargs:  #50 (line in Coconut source)
                        _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #50 (line in Coconut source)
                example = _coconut_match_set_name_example  #50 (line in Coconut source)

                return _coconut_tail_call_of(method(example, "__controlT__"))(  #51 (line in Coconut source)
                    lambda run: withRunInIO(lambda run_io: inner(_coconut_base_compose(run, (run_io, 0, False)))))  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #54 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #54 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                example = _coconut_match_set_name_example  #54 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadUnliftIO", example)  #54 (line in Coconut source)



        if _coconut_match_check_0 is False:  #42 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_run_at', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)




@_coconut_tco  #57 (line in Coconut source)
def withRunInIO(inner: _Inner) -> T.Any:  #57 (line in Coconut source)
    """
    withRunInIO :: MonadUnliftIO m => ((forall a. m a -> IO a) -> IO b) -> m b
    -- inner gets a function that turns actions into IO
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("withRunInIO", _coconut_partial(_with_run_at, inner))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRunInIO)  #57 (line in Coconut source)


class UnliftIO(_coconut.NamedTuple("UnliftIO", [("unliftIO", '_coconut.typing.Callable[[T.Any], IO[T.Any]]')])):  #65 (line in Coconut source)
    """
    newtype UnliftIO m = UnliftIO {unliftIO :: forall a. m a -> IO a}
    -- a function that turns actions into IO
    """  #69 (line in Coconut source)


    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('unliftIO',)  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        unliftIO: _coconut.typing.Callable[[T.Any], IO[T.Any]]  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unliftIO,) = _coconut.data_field_getters(1)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unliftIO',))  #65 (line in Coconut source)

unliftIO = ((lambda _coconut_obj: _coconut_obj.unliftIO) if TYPE_CHECKING else _coconut.operator.attrgetter("unliftIO"))  #72 (line in Coconut source)

#: askUnliftIO :: MonadUnliftIO m => m (UnliftIO m)
askUnliftIO: T.Any = withRunInIO(_coconut_base_compose(UnliftIO, (pure, 0, False)))  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)

#: askRunInIO :: MonadUnliftIO m => m (m a -> IO a)
askRunInIO: T.Any = withRunInIO(pure)  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def withUnliftIO(inner: _coconut.typing.Callable[[UnliftIO], T.Any]) -> T.Any:  #81 (line in Coconut source)
    """
    withUnliftIO :: MonadUnliftIO m => (UnliftIO m -> IO a) -> m a
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(_coconut_base_compose(UnliftIO, (inner, 0, False)))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withUnliftIO)  #81 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def toIO(m: T.Any) -> T.Any:  #88 (line in Coconut source)
    """
    toIO :: MonadUnliftIO m => m a -> m (IO a)
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: pure(run(m)))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toIO)  #88 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def wrappedWithRunInIO(  #95 (line in Coconut source)
    wrap: _coconut.typing.Callable[[T.Any], T.Any],  #96 (line in Coconut source)
    unwrap: _coconut.typing.Callable[[T.Any], T.Any],  #97 (line in Coconut source)
    inner: _Inner  #98 (line in Coconut source)
    ) -> T.Any:  #99 (line in Coconut source)
    """
    wrappedWithRunInIO :: MonadUnliftIO n => (n b -> m b) -> (forall a. m a -> n a) -> ((forall a. m a -> IO a) -> IO b) -> m b
    -- withRunInIO for a monad m that's a wrapper around another n, for
    --  defining __withRunInIO__
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(wrap)(withRunInIO(lambda run: inner(_coconut_base_compose(unwrap, (run, 0, False)))))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrappedWithRunInIO)  #95 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def liftIOOp(op: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #108 (line in Coconut source)
    """
    liftIOOp :: MonadUnliftIO m => (IO a -> IO b) -> m a -> m b
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: op(run(m)))  #112 (line in Coconut source)


# Lifting functions (which isn't in Haskell):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIOOp)  #108 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.ParamSpec("_coconut_typevar_P_0")  #118 (line in Coconut source)

def lifted(func: _coconut.typing.Callable[_coconut_typevar_P_0, IO[T.Any]]) -> _coconut.typing.Callable[_coconut_typevar_P_0, T.Any]:  #118 (line in Coconut source)
    """
    lifted(func) is func, a function that returns an IO, for any MonadIO: e.g.
    lifted(putStrLn) is putStrLn ..> liftIO.
    """  #122 (line in Coconut source)
    @_wraps(func)  #123 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    def in_any_monad(*args, **kwargs):  #124 (line in Coconut source)
        return _coconut_tail_call_of(liftIO)(func(*args, **kwargs))  #124 (line in Coconut source)

    return in_any_monad  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lifted)  #118 (line in Coconut source)


if TYPE_CHECKING:  #128 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    def _run_arg(run: _coconut.typing.Callable[[T.Any], T.Any], arg: T.Any) -> T.Any:  #128 (line in Coconut source)
        """An action as an IO, or a function that returns actions as one that returns IOs."""  #128 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(Monadic, _coconut.typing.cast(Monadic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #131 (line in Coconut source)
        if _coconut.is_instance(arg, _coconut_case_instance_1):  #131 (line in Coconut source)
            m = arg  #131 (line in Coconut source)
            return run(m)  #131 (line in Coconut source)
        func = arg  #132 (line in Coconut source)
        return _coconut_base_compose(func, (run, 0, False))  #132 (line in Coconut source)


else:  #128 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    @_coconut_match_params('2 run, arg', {"run": '_coconut.typing.Callable[[T.Any], T.Any]', "arg": 'T.Any', "return": 'T.Any'})  #128 (line in Coconut source)
    def _run_arg(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)
        """An action as an IO, or a function that returns actions as one that returns IOs."""  #128 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #128 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #128 (line in Coconut source)
        if not _coconut_match_check_1:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #131 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #131 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_5  #131 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, Monadic):  #131 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_6  #131 (line in Coconut source)
                    if not _coconut_match_kwargs:  #131 (line in Coconut source)
                        _coconut_match_check_1 = True  #131 (line in Coconut source)
            if _coconut_match_check_1:  #131 (line in Coconut source)
                run = _coconut_match_set_name_run  #131 (line in Coconut source)
                m = _coconut_match_set_name_m  #131 (line in Coconut source)

                return _coconut_tail_call_of(run)(m)  #131 (line in Coconut source)

        if not _coconut_match_check_1:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #132 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #132 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_7  #132 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_1 = True  #132 (line in Coconut source)
            if _coconut_match_check_1:  #132 (line in Coconut source)
                run = _coconut_match_set_name_run  #132 (line in Coconut source)
                func = _coconut_match_set_name_func  #132 (line in Coconut source)

                return _coconut_base_compose(func, (run, 0, False))  #132 (line in Coconut source)



        if _coconut_match_check_1 is False:  #128 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_arg', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)




def unlifted(func: _coconut.typing.Callable[..., T.Any], *which: int) -> _coconut.typing.Callable[..., T.Any]:  #135 (line in Coconut source)
    """
    unlifted(func, *which) is func, a function that returns an IO, for any
    MonadUnliftIO, where which are the positions of the arguments that are
    actions, or functions that return actions: e.g. unlifted(timeout, 1).
    """  #140 (line in Coconut source)

    @_wraps(func)  #142 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def in_any_monad(*args):  #143 (line in Coconut source)
        return _coconut_tail_call_of(withRunInIO)(lambda run: func(*(  #143 (line in Coconut source)
            _run_arg(run, arg) if i in which else arg for i, arg in enumerate(args))))  #144 (line in Coconut source)


    return in_any_monad  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlifted)  #135 (line in Coconut source)


def _run_unmasker(run: _coconut.typing.Callable[[T.Any], T.Any], body: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #150 (line in Coconut source)
    """A function that gets one that runs an action unmasked, and returns an action, for IO."""  #151 (line in Coconut source)
    return lambda unmask: run(body(lambda m: liftIO(unmask(run(m)))))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_unmasker)  #150 (line in Coconut source)


def _with_unmask(func: _coconut.typing.Callable[..., T.Any], at: int, *which: int) -> _coconut.typing.Callable[..., T.Any]:  #155 (line in Coconut source)
    """unlifted, where the argument numbered at is a function that gets one that runs an action unmasked."""  #156 (line in Coconut source)

    @_wraps(func)  #158 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    def in_any_monad(*args):  #159 (line in Coconut source)
        return _coconut_tail_call_of(withRunInIO)(lambda run: func(*(  #159 (line in Coconut source)
            _run_unmasker(run, arg) if i == at else _run_arg(run, arg) if i in which else arg  #160 (line in Coconut source)
            for i, arg in enumerate(args))))  #161 (line in Coconut source)


    return in_any_monad  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_unmask)  #155 (line in Coconut source)


__all__ = [  #167 (line in Coconut source)
    "MonadIO",  #168 (line in Coconut source)
    "liftIO",  #169 (line in Coconut source)
    "MonadUnliftIO",  #170 (line in Coconut source)
    "withRunInIO",  #171 (line in Coconut source)
    "UnliftIO",  #172 (line in Coconut source)
    "unliftIO",  #173 (line in Coconut source)
    "askUnliftIO",  #174 (line in Coconut source)
    "askRunInIO",  #175 (line in Coconut source)
    "withUnliftIO",  #176 (line in Coconut source)
    "toIO",  #177 (line in Coconut source)
    "wrappedWithRunInIO",  #178 (line in Coconut source)
    "liftIOOp",  #179 (line in Coconut source)
    "lifted",  #180 (line in Coconut source)
    "unlifted"]  #181 (line in Coconut source)
