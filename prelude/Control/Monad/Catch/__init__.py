#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4d52064b

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../../prelude-source/Control/Monad/Catch/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Catch: Control.Exception's functions, for any monad that can
hold an exception (as in the exceptions package):

    MonadThrow   throwM
    MonadCatch   catch, handle, try_, catches, onException, ...
    MonadMask    mask, generalBracket, bracket, finally_, ...

IO is all three, as are STM (which can only be interrupted between
transactions) and Either with an exception in its Left. So is any stack of
monad transformers over one of them, except for ContT and LogicT, whose
continuations could run the end of a bracket any number of times. Maybe,
lists, and Expecteds are just MonadThrows. As in Control.Exception, the
annotation on a handler's parameter says which exceptions it catches.

An ExceptT or a MaybeT over IO has two ways to fail: catch only sees
exceptions, not Lefts or Nothings (use catchError for those), but bracket
and finally_ release their resource either way.

Instances: a static __throwM__(exc) method; __catch__(self, handler), which
passes the handler every BaseException; and, for MonadMask, the static
methods __mask__(body) and __uninterruptibleMask__(body), and optionally
__generalBracket__(self, release, use). Transformers without them lift them
to their inner monad (see Control.Monad.Trans.Control).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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



if TYPE_CHECKING:  #27 (line in Coconut source)
    import typing as T  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    try:  #27 (line in Coconut source)
        T = _coconut.typing  #27 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #27 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #27 (line in Coconut source)

from prelude.base.instances import defines  #29 (line in Coconut source)
from prelude.base.instances import method  #29 (line in Coconut source)
from prelude.base.classes import fmap  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import bind  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import seqM  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import pure  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import asTypeOf  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import Polymorphic  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import Pure as _Pure  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import Deferred  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import ByType  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import is_expected  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import noInstance  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.io import IO  #43 (line in Coconut source)
from prelude.base.io import asIO  #43 (line in Coconut source)
from prelude.base.io import unIO  #43 (line in Coconut source)
from prelude.base.types import Left  #44 (line in Coconut source)
from prelude.base.types import Right  #44 (line in Coconut source)
from prelude.base.types import Maybe  #44 (line in Coconut source)
from prelude.base.types import Just  #44 (line in Coconut source)
from prelude.base.types import Nothing  #44 (line in Coconut source)
from prelude.base.types import nothing  #44 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #45 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #46 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  #46 (line in Coconut source)
from prelude.Control.Monad.STM import _catch as _catch_stm  #46 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _layer  #47 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _restored  #47 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _result  #47 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_catch  #47 (line in Coconut source)
import prelude.Control.Exception as _E  #48 (line in Coconut source)
from prelude.Control.Exception import SomeException  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Control.Exception import IOError  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Control.Exception import Handler  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Control.Exception import toException  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Control.Exception import fromException  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Control.Exception import displayException  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Control.Exception import _attempt  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Control.Exception import _handled_type  # NOQA (re-exported)  #49 (line in Coconut source)


# The classes:


class MonadThrow(T.Protocol):  #64 (line in Coconut source)
    """
    class Monad m => MonadThrow m where
        throwM :: Exception e => e -> m a
    """  #68 (line in Coconut source)
    @staticmethod  #69 (line in Coconut source)
    def __throwM__(exc: BaseException, /) -> T.Any:  #70 (line in Coconut source)
        ...  #70 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #70 (line in Coconut source)

class MonadCatch(MonadThrow, T.Protocol):  #73 (line in Coconut source)
    """
    class MonadThrow m => MonadCatch m where
        catch :: Exception e => m a -> (e -> m a) -> m a
    """  #77 (line in Coconut source)
    def __catch__(self, handler: _coconut.typing.Callable[[BaseException], T.Any], /) -> T.Any:  #78 (line in Coconut source)
        ...  #78 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #78 (line in Coconut source)

class MonadMask(MonadCatch, T.Protocol):  #81 (line in Coconut source)
    """
    class MonadCatch m => MonadMask m where
        mask :: ((forall a. m a -> m a) -> m b) -> m b
        uninterruptibleMask :: ((forall a. m a -> m a) -> m b) -> m b
        generalBracket :: m a -> (a -> ExitCase b -> m c) -> (a -> m b) -> m (b, c)
    """  #87 (line in Coconut source)
    @staticmethod  #88 (line in Coconut source)
    def __mask__(body: T.Any, /) -> T.Any:  #89 (line in Coconut source)
        ...  #89 (line in Coconut source)


    @staticmethod  #91 (line in Coconut source)
    def __uninterruptibleMask__(body: T.Any, /) -> T.Any:  #92 (line in Coconut source)
        ...  #92 (line in Coconut source)


    def __generalBracket__(self, release: T.Any, use: T.Any, /) -> T.Any:  #94 (line in Coconut source)
        ...  #94 (line in Coconut source)


# Throwing:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #94 (line in Coconut source)

if TYPE_CHECKING:  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    def _throw_at(exc: BaseException, example: T.Any) -> T.Any:  #100 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    @_coconut_match_params('0 exc, example', {"exc": 'BaseException', "example": 'T.Any', "return": 'T.Any'})  #101 (line in Coconut source)
    def _throw_at(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #100 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #100 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #100 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #100 (line in Coconut source)
        if TYPE_CHECKING:  #100 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #100 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #100 (line in Coconut source)
        if not _coconut_match_check_0:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut_sentinel  #102 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                exc = _coconut_sentinel  #102 (line in Coconut source)
                example = _coconut_sentinel  #102 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #102 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #102 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_0  #102 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_1  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                if _coconut_match_set_name_exc is not _coconut_sentinel:  #102 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #102 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #102 (line in Coconut source)
                    example = _coconut_match_set_name_example  #102 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(example, "__throwM__")):  #102 (line in Coconut source)
                _coconut_match_check_0 = False  #102 (line in Coconut source)

            if _coconut_match_check_0:  #102 (line in Coconut source)

                    if TYPE_CHECKING:  #102 (line in Coconut source)
                        assert (defines)(example, "__throwM__")  #102 (line in Coconut source)
                    return _coconut_tail_call_of(method(example, "__throwM__"))(exc)  #102 (line in Coconut source)

        if not _coconut_match_check_0:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #103 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut_sentinel  #103 (line in Coconut source)
            if TYPE_CHECKING:  #103 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #103 (line in Coconut source)
                exc = _coconut_sentinel  #103 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("exc" not in _coconut_match_kwargs):  #103 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], IO):  #103 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_args[0]  #103 (line in Coconut source)
                    if not _coconut_match_kwargs:  #103 (line in Coconut source)
                        _coconut_match_check_0 = True  #103 (line in Coconut source)
            if _coconut_match_check_0:  #103 (line in Coconut source)
                if _coconut_match_set_name_exc is not _coconut_sentinel:  #103 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #103 (line in Coconut source)

            if _coconut_match_check_0:  #103 (line in Coconut source)

                    return _coconut_tail_call_of(_E.throwIO)(exc)  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #104 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut_sentinel  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #104 (line in Coconut source)
                exc = _coconut_sentinel  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("exc" not in _coconut_match_kwargs):  #104 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], STM):  #104 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_args[0]  #104 (line in Coconut source)
                    if not _coconut_match_kwargs:  #104 (line in Coconut source)
                        _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                if _coconut_match_set_name_exc is not _coconut_sentinel:  #104 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #104 (line in Coconut source)

            if _coconut_match_check_0:  #104 (line in Coconut source)

                    return _coconut_tail_call_of(throwSTM)(exc)  #104 (line in Coconut source)

        if not _coconut_match_check_0:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #105 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut_sentinel  #105 (line in Coconut source)
            if TYPE_CHECKING:  #105 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #105 (line in Coconut source)
                exc = _coconut_sentinel  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("exc" not in _coconut_match_kwargs):  #105 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], (Left, Right)):  #105 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_args[0]  #105 (line in Coconut source)
                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                        _coconut_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)
                if _coconut_match_set_name_exc is not _coconut_sentinel:  #105 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #105 (line in Coconut source)

            if _coconut_match_check_0:  #105 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(exc)  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #106 (line in Coconut source)
            if _coconut_match_args_len == 2:  #106 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], (Just, Nothing)):  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_0 = True  #106 (line in Coconut source)

            if _coconut_match_check_0:  #106 (line in Coconut source)

                    return nothing  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut_sentinel  #107 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #107 (line in Coconut source)
                exc = _coconut_sentinel  #107 (line in Coconut source)
                example = _coconut_sentinel  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #107 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #107 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_3):  #107 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_2  #107 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #107 (line in Coconut source)
                    if not _coconut_match_kwargs:  #107 (line in Coconut source)
                        _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                if _coconut_match_set_name_exc is not _coconut_sentinel:  #107 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #107 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #107 (line in Coconut source)
                    example = _coconut_match_set_name_example  #107 (line in Coconut source)

            if _coconut_match_check_0:  #107 (line in Coconut source)

                    return _coconut_tail_call_of(type(example))(error=exc)  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut_sentinel  #108 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #108 (line in Coconut source)
                exc = _coconut_sentinel  #108 (line in Coconut source)
                example = _coconut_sentinel  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #108 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #108 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_4  #108 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_5  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                if _coconut_match_set_name_exc is not _coconut_sentinel:  #108 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #108 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #108 (line in Coconut source)
                    example = _coconut_match_set_name_example  #108 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(example, "__lift__")):  #108 (line in Coconut source)
                _coconut_match_check_0 = False  #108 (line in Coconut source)

            if _coconut_match_check_0:  #108 (line in Coconut source)

                    if TYPE_CHECKING:  #108 (line in Coconut source)
                        assert (defines)(example, "__lift__")  #108 (line in Coconut source)
                    return _coconut_tail_call_of(method(example, "__lift__"))(throwM(exc))  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
                example = _coconut_sentinel  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #109 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, (list, tuple)):  #109 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_6  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #109 (line in Coconut source)
                    example = _coconut_match_set_name_example  #109 (line in Coconut source)

            if _coconut_match_check_0:  #109 (line in Coconut source)

                    return _coconut_tail_call_of(type(example))()  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                example = _coconut_sentinel  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #110 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_7  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #110 (line in Coconut source)
                    example = _coconut_match_set_name_example  #110 (line in Coconut source)

            if _coconut_match_check_0:  #110 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("MonadThrow", example)  #110 (line in Coconut source)



        if _coconut_match_check_0 is False:  #100 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _throw_at:', _coconut_match_args)  #100 (line in Coconut source)




class ThrowM(_coconut.collections.namedtuple("ThrowM", ('exc',)), Polymorphic):  #113 (line in Coconut source)
    """throwM(exc) before it knows what MonadThrow it's in."""  #114 (line in Coconut source)

    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('exc',)  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exc,) = _coconut.data_field_getters(1)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)

    @_coconut_tco  #116 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #116 (line in Coconut source)
        return _coconut_tail_call_of(_throw_at)(self.exc, example)  #116 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #118 (line in Coconut source)
        return self  #118 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #120 (line in Coconut source)
        return self  #120 (line in Coconut source)


    def __repr__(self) -> str:  #122 (line in Coconut source)
        return "throwM({_coconut_format_0!r})".format(_coconut_format_0=(self.exc))  #122 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #122 (line in Coconut source)

def throwM(exc: BaseException) -> T.Any:  #125 (line in Coconut source)
    """
    throwM :: (MonadThrow m, Exception e) => e -> m a
    """  #128 (line in Coconut source)
    return ThrowM(exc)  #129 (line in Coconut source)


# Catching:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwM)  #125 (line in Coconut source)


if TYPE_CHECKING:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def _catch_all(m: T.Any, handler: _coconut.typing.Callable[[BaseException], T.Any]) -> T.Any:  #135 (line in Coconut source)
        """Runs handler on any BaseException that m throws."""  #135 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    @_coconut_match_params('0 m, handler', {"m": 'T.Any', "handler": '_coconut.typing.Callable[[BaseException], T.Any]', "return": 'T.Any'})  #136 (line in Coconut source)
    def _catch_all(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
        """Runs handler on any BaseException that m throws."""  #135 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #135 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #135 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #135 (line in Coconut source)
        if TYPE_CHECKING:  #135 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #135 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #135 (line in Coconut source)
        if not _coconut_match_check_1:  #138 (line in Coconut source)
            if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], ThrowM)):  #138 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #138 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #138 (line in Coconut source)
                if TYPE_CHECKING:  #138 (line in Coconut source)
                    exc = _coconut_sentinel  #138 (line in Coconut source)
                    handler = _coconut_sentinel  #138 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #138 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #138 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, ThrowM):  #138 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_8, ThrowM, 'ThrowM', 1)  #138 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_9  #138 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #138 (line in Coconut source)
                            _coconut_match_set_name_exc = _coconut_match_temp_10[0]  #138 (line in Coconut source)
                            if not _coconut_match_kwargs:  #138 (line in Coconut source)
                                _coconut_match_check_1 = True  #138 (line in Coconut source)
                if _coconut_match_check_1:  #138 (line in Coconut source)
                    if _coconut_match_set_name_exc is not _coconut_sentinel:  #138 (line in Coconut source)
                        exc = _coconut_match_set_name_exc  #138 (line in Coconut source)
                    if _coconut_match_set_name_handler is not _coconut_sentinel:  #138 (line in Coconut source)
                        handler = _coconut_match_set_name_handler  #138 (line in Coconut source)

            if _coconut_match_check_1:  #138 (line in Coconut source)

                    return _coconut_tail_call_of(handler)(exc)  #138 (line in Coconut source)

        if not _coconut_match_check_1:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #139 (line in Coconut source)
            if TYPE_CHECKING:  #139 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #139 (line in Coconut source)
                m = _coconut_sentinel  #139 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #139 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _Pure):  #139 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #139 (line in Coconut source)
                    if not _coconut_match_kwargs:  #139 (line in Coconut source)
                        _coconut_match_check_1 = True  #139 (line in Coconut source)
            if _coconut_match_check_1:  #139 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #139 (line in Coconut source)
                    m = _coconut_match_set_name_m  #139 (line in Coconut source)

            if _coconut_match_check_1:  #139 (line in Coconut source)

                    return m  #139 (line in Coconut source)

        if not _coconut_match_check_1:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #140 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #140 (line in Coconut source)
                m = _coconut_sentinel  #140 (line in Coconut source)
                handler = _coconut_sentinel  #140 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #140 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #140 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, Polymorphic):  #140 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_11  #140 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_12  #140 (line in Coconut source)
                    if not _coconut_match_kwargs:  #140 (line in Coconut source)
                        _coconut_match_check_1 = True  #140 (line in Coconut source)
            if _coconut_match_check_1:  #140 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #140 (line in Coconut source)
                    m = _coconut_match_set_name_m  #140 (line in Coconut source)
                if _coconut_match_set_name_handler is not _coconut_sentinel:  #140 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #140 (line in Coconut source)

            if _coconut_match_check_1:  #140 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(m, _coconut_complex_partial(_catch_all, {1: handler}, 2, ()))  #140 (line in Coconut source)

        if not _coconut_match_check_1:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #141 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #141 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #141 (line in Coconut source)
                m = _coconut_sentinel  #141 (line in Coconut source)
                handler = _coconut_sentinel  #141 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #141 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #141 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_13  #141 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_14  #141 (line in Coconut source)
                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                    _coconut_match_check_1 = True  #141 (line in Coconut source)
            if _coconut_match_check_1:  #141 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #141 (line in Coconut source)
                    m = _coconut_match_set_name_m  #141 (line in Coconut source)
                if _coconut_match_set_name_handler is not _coconut_sentinel:  #141 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #141 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(m, "__catch__")):  #141 (line in Coconut source)
                _coconut_match_check_1 = False  #141 (line in Coconut source)

            if _coconut_match_check_1:  #141 (line in Coconut source)

                    if TYPE_CHECKING:  #141 (line in Coconut source)
                        assert (defines)(m, "__catch__")  #141 (line in Coconut source)
                    return _coconut_tail_call_of(method(m, "__catch__"))(handler)  #141 (line in Coconut source)

        if not _coconut_match_check_1:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #142 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #142 (line in Coconut source)
            if TYPE_CHECKING:  #142 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #142 (line in Coconut source)
                m = _coconut_sentinel  #142 (line in Coconut source)
                handler = _coconut_sentinel  #142 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #142 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #142 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, IO):  #142 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_15  #142 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_16  #142 (line in Coconut source)
                    if not _coconut_match_kwargs:  #142 (line in Coconut source)
                        _coconut_match_check_1 = True  #142 (line in Coconut source)
            if _coconut_match_check_1:  #142 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #142 (line in Coconut source)
                    m = _coconut_match_set_name_m  #142 (line in Coconut source)
                if _coconut_match_set_name_handler is not _coconut_sentinel:  #142 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #142 (line in Coconut source)

            if _coconut_match_check_1:  #142 (line in Coconut source)

                    return _coconut_tail_call_of(IO)(lambda: _attempt(m).handle(BaseException, _coconut_base_compose(handler, (asIO, 0, False), (unIO, 0, False))).unwrap())  #142 (line in Coconut source)

        if not _coconut_match_check_1:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #143 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #143 (line in Coconut source)
                m = _coconut_sentinel  #143 (line in Coconut source)
                handler = _coconut_sentinel  #143 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #143 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #143 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_17, STM):  #143 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_17  #143 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_18  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_1 = True  #143 (line in Coconut source)
            if _coconut_match_check_1:  #143 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #143 (line in Coconut source)
                    m = _coconut_match_set_name_m  #143 (line in Coconut source)
                if _coconut_match_set_name_handler is not _coconut_sentinel:  #143 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #143 (line in Coconut source)

            if _coconut_match_check_1:  #143 (line in Coconut source)

                    return _coconut_tail_call_of(STM)(_coconut_partial(_catch_stm, BaseException, m, handler))  #143 (line in Coconut source)

        if not _coconut_match_check_1:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #144 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #144 (line in Coconut source)
                m = _coconut_sentinel  #144 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #144 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Right):  #144 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #144 (line in Coconut source)
                    if not _coconut_match_kwargs:  #144 (line in Coconut source)
                        _coconut_match_check_1 = True  #144 (line in Coconut source)
            if _coconut_match_check_1:  #144 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #144 (line in Coconut source)
                    m = _coconut_match_set_name_m  #144 (line in Coconut source)

            if _coconut_match_check_1:  #144 (line in Coconut source)

                    return m  #144 (line in Coconut source)

        if not _coconut_match_check_1:  #145 (line in Coconut source)
            if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], Left)):  #145 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #145 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #145 (line in Coconut source)
                if TYPE_CHECKING:  #145 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #145 (line in Coconut source)
                    exc = _coconut_sentinel  #145 (line in Coconut source)
                    handler = _coconut_sentinel  #145 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #145 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #145 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Left):  #145 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, Left, 'Left', 1)  #145 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_20  #145 (line in Coconut source)
                        if (_coconut_match_temp_21 is not None) and ((isinstance)(_coconut_match_temp_21[0], BaseException)):  #145 (line in Coconut source)
                            _coconut_match_set_name_exc = _coconut_match_temp_21[0]  #145 (line in Coconut source)
                            if not _coconut_match_kwargs:  #145 (line in Coconut source)
                                _coconut_match_check_1 = True  #145 (line in Coconut source)
                if _coconut_match_check_1:  #145 (line in Coconut source)
                    if _coconut_match_set_name_exc is not _coconut_sentinel:  #145 (line in Coconut source)
                        exc = _coconut_match_set_name_exc  #145 (line in Coconut source)
                    if _coconut_match_set_name_handler is not _coconut_sentinel:  #145 (line in Coconut source)
                        handler = _coconut_match_set_name_handler  #145 (line in Coconut source)

            if _coconut_match_check_1:  #145 (line in Coconut source)

                    return _coconut_tail_call_of((asTypeOf))(handler(exc), Left(exc))  #145 (line in Coconut source)

        if not _coconut_match_check_1:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #146 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #146 (line in Coconut source)
                m = _coconut_sentinel  #146 (line in Coconut source)
                handler = _coconut_sentinel  #146 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #146 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #146 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_22  #146 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_23  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_1 = True  #146 (line in Coconut source)
            if _coconut_match_check_1:  #146 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #146 (line in Coconut source)
                    m = _coconut_match_set_name_m  #146 (line in Coconut source)
                if _coconut_match_set_name_handler is not _coconut_sentinel:  #146 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #146 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(m, "__controlT__")):  #146 (line in Coconut source)
                _coconut_match_check_1 = False  #146 (line in Coconut source)

            if _coconut_match_check_1:  #146 (line in Coconut source)

                    if TYPE_CHECKING:  #146 (line in Coconut source)
                        assert (defines)(m, "__controlT__")  #146 (line in Coconut source)
                    return _coconut_tail_call_of(_lift_catch)(m, _catch_all, m, handler)  #146 (line in Coconut source)

        if not _coconut_match_check_1:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #147 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #147 (line in Coconut source)
                m = _coconut_sentinel  #147 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #147 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #147 (line in Coconut source)
                if not _coconut_match_kwargs:  #147 (line in Coconut source)
                    _coconut_match_check_1 = True  #147 (line in Coconut source)
            if _coconut_match_check_1:  #147 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #147 (line in Coconut source)
                    m = _coconut_match_set_name_m  #147 (line in Coconut source)

            if _coconut_match_check_1:  #147 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("MonadCatch", m)  #147 (line in Coconut source)



        if _coconut_match_check_1 is False:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _catch_all:', _coconut_match_args)  #135 (line in Coconut source)




@_coconut_tco  #150 (line in Coconut source)
def _catch_type(exc_type: T.Any, m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #150 (line in Coconut source)
    return _coconut_tail_call_of(_catch_all)(m, lambda exc: handler(exc) if (isinstance)(exc, exc_type) else throwM(exc))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch_type)  #150 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def catch(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #154 (line in Coconut source)
    """
    catch :: (MonadCatch m, Exception e) => m a -> (e -> m a) -> m a
    -- catches the exception type that handler's parameter is annotated with
    --  (any Exception if it isn't)
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(_handled_type(handler), m, handler)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catch)  #154 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def handle(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #163 (line in Coconut source)
    """
    handle :: (MonadCatch m, Exception e) => (e -> m a) -> m a -> m a
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(catch)(m, handler)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle)  #163 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def catchAll(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #170 (line in Coconut source)
    """
    catchAll :: MonadCatch m => m a -> (SomeException -> m a) -> m a
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(SomeException, m, handler)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchAll)  #170 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def handleAll(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #177 (line in Coconut source)
    """
    handleAll :: MonadCatch m => (SomeException -> m a) -> m a -> m a
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(catchAll)(m, handler)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleAll)  #177 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def catchIOError(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #184 (line in Coconut source)
    """
    catchIOError :: MonadCatch m => m a -> (IOError -> m a) -> m a
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(OSError, m, handler)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchIOError)  #184 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def handleIOError(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #191 (line in Coconut source)
    """
    handleIOError :: MonadCatch m => (IOError -> m a) -> m a -> m a
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(catchIOError)(m, handler)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleIOError)  #191 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def catchJust(pred: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #198 (line in Coconut source)
    """
    catchJust :: (MonadCatch m, Exception e) => (e -> Maybe b) -> m a -> (b -> m a) -> m a
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(_handled_type(pred), m, lambda exc: _handle_just(pred(exc), handler, exc))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchJust)  #198 (line in Coconut source)


if TYPE_CHECKING:  #205 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    def _handle_just(selected: Maybe[T.Any], handler: _coconut.typing.Callable[[T.Any], T.Any], exc: BaseException) -> T.Any:  #205 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #205 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(selected: Maybe[T.Any], handler: _coconut.typing.Callable[[T.Any], T.Any], exc: BaseException) -> None:  #205 (line in Coconut source)
        if _coconut.isinstance(selected, Just) or _coconut.isinstance(selected, Nothing):  #205 (line in Coconut source)
            pass  #205 (line in Coconut source)
        else:  #205 (line in Coconut source)
            _coconut.match_must_be_total(selected)  #205 (line in Coconut source)

else:  #205 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    @_coconut_match_params('1 selected, handler, exc', {"selected": 'Maybe[T.Any]', "handler": '_coconut.typing.Callable[[T.Any], T.Any]', "exc": 'BaseException', "return": 'T.Any'})  #206 (line in Coconut source)
    def _handle_just(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #205 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #205 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #205 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #205 (line in Coconut source)
        if TYPE_CHECKING:  #205 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #205 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #205 (line in Coconut source)
        if not _coconut_match_check_2:  #207 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 3)) and (_coconut.isinstance(_coconut_match_args[0], Just)):  #207 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #207 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #207 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #207 (line in Coconut source)
                if TYPE_CHECKING:  #207 (line in Coconut source)
                    b = _coconut_sentinel  #207 (line in Coconut source)
                    handler = _coconut_sentinel  #207 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("handler" not in _coconut_match_kwargs):  #207 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #207 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_args[1]  #207 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, Just):  #207 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1)  #207 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #207 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_25[0]  #207 (line in Coconut source)
                            if not _coconut_match_kwargs:  #207 (line in Coconut source)
                                _coconut_match_check_2 = True  #207 (line in Coconut source)
                if _coconut_match_check_2:  #207 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #207 (line in Coconut source)
                        b = _coconut_match_set_name_b  #207 (line in Coconut source)
                    if _coconut_match_set_name_handler is not _coconut_sentinel:  #207 (line in Coconut source)
                        handler = _coconut_match_set_name_handler  #207 (line in Coconut source)

            if _coconut_match_check_2:  #207 (line in Coconut source)

                    return _coconut_tail_call_of(handler)(b)  #207 (line in Coconut source)

        if not _coconut_match_check_2:  #208 (line in Coconut source)
            if TYPE_CHECKING or ((2 <= _coconut_match_args_len <= 3)) and (_coconut.isinstance(_coconut_match_args[0], Nothing)):  #208 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #208 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #208 (line in Coconut source)
                if TYPE_CHECKING:  #208 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #208 (line in Coconut source)
                    exc = _coconut_sentinel  #208 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("exc" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #208 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("exc")  #208 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, Nothing):  #208 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_26, Nothing, 'Nothing', 0)  #208 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_27  #208 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #208 (line in Coconut source)
                            if not _coconut_match_kwargs:  #208 (line in Coconut source)
                                _coconut_match_check_2 = True  #208 (line in Coconut source)
                if _coconut_match_check_2:  #208 (line in Coconut source)
                    if _coconut_match_set_name_exc is not _coconut_sentinel:  #208 (line in Coconut source)
                        exc = _coconut_match_set_name_exc  #208 (line in Coconut source)

            if _coconut_match_check_2:  #208 (line in Coconut source)

                    return _coconut_tail_call_of(throwM)(exc)  #208 (line in Coconut source)



        if _coconut_match_check_2 is False:  #205 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _handle_just:', _coconut_match_args)  #205 (line in Coconut source)




@_coconut_tco  #211 (line in Coconut source)
def handleJust(pred: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #211 (line in Coconut source)
    """
    handleJust :: (MonadCatch m, Exception e) => (e -> Maybe b) -> (b -> m a) -> m a -> m a
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(pred, m, handler)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleJust)  #211 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def catchIf(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #218 (line in Coconut source)
    """
    catchIf :: (MonadCatch m, Exception e) => (e -> Bool) -> m a -> (e -> m a) -> m a
    -- e.g. catchIf(isDoesNotExistError, readFile(path), const(pure("")))
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(_handled_type(handler), m, lambda exc: handler(exc) if pred(exc) else throwM(exc))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchIf)  #218 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def handleIf(pred: _coconut.typing.Callable[[T.Any], bool], handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #226 (line in Coconut source)
    """
    handleIf :: (MonadCatch m, Exception e) => (e -> Bool) -> (e -> m a) -> m a -> m a
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(catchIf)(pred, m, handler)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleIf)  #226 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def try_(m: T.Any, exc_type: T.Any=Exception) -> T.Any:  #233 (line in Coconut source)
    """
    try :: (MonadCatch m, Exception e) => m a -> m (Either e a)
    -- catches exceptions of type exc_type (by default, any Exception)
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(exc_type, fmap(Right, m), _coconut_base_compose(Left, (pure, 0, False)))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #233 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def tryJust(pred: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], m: T.Any) -> T.Any:  #241 (line in Coconut source)
    """
    tryJust :: (MonadCatch m, Exception e) => (e -> Maybe b) -> m a -> m (Either b a)
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(pred, fmap(Right, m), _coconut_base_compose(Left, (pure, 0, False)))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryJust)  #241 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def catches(m: T.Any, handlers: _coconut.typing.Iterable[Handler[T.Any]]) -> T.Any:  #248 (line in Coconut source)
    """
    catches :: MonadCatch m => m a -> [Handler m a] -> m a
    -- handles an exception with the first handler that catches its type
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(_catch_all)(m, _coconut_partial(_first_handler, tuple(handlers)))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catches)  #248 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def _first_handler(handlers: T.Tuple[Handler[T.Any], ...], exc: BaseException) -> T.Any:  #256 (line in Coconut source)
    return _coconut_tail_call_of(next((h.handler for h in handlers if (isinstance)(exc, _handled_type(h.handler))), throwM))(exc)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_handler)  #256 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def onException(m: T.Any, handler: T.Any) -> T.Any:  #260 (line in Coconut source)
    """
    onException :: MonadCatch m => m a -> m b -> m a
    -- runs handler and rethrows if m throws an exception (but not if it
    --  fails in some other way: see onError)
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(_catch_all)(m, lambda exc: (seqM)(handler, throwM(exc)))  #266 (line in Coconut source)


# Masking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onException)  #260 (line in Coconut source)


if TYPE_CHECKING:  #272 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    def _mask_at(name: str, body: T.Any, example: T.Any) -> T.Any:  #272 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #272 (line in Coconut source)
else:  #272 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    @_coconut_match_params('0 name, body, example', {"name": 'str', "body": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #273 (line in Coconut source)
    def _mask_at(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #272 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #272 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #272 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #272 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #272 (line in Coconut source)
        if TYPE_CHECKING:  #272 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #272 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #272 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #272 (line in Coconut source)
        if not _coconut_match_check_3:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #274 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #274 (line in Coconut source)
            _coconut_match_set_name_body = _coconut_sentinel  #274 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                name = _coconut_sentinel  #274 (line in Coconut source)
                body = _coconut_sentinel  #274 (line in Coconut source)
                example = _coconut_sentinel  #274 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("body" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #274 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("body")  #274 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #274 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_29  #274 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_temp_30  #274 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_31  #274 (line in Coconut source)
                if not _coconut_match_kwargs:  #274 (line in Coconut source)
                    _coconut_match_check_3 = True  #274 (line in Coconut source)
            if _coconut_match_check_3:  #274 (line in Coconut source)
                if _coconut_match_set_name_name is not _coconut_sentinel:  #274 (line in Coconut source)
                    name = _coconut_match_set_name_name  #274 (line in Coconut source)
                if _coconut_match_set_name_body is not _coconut_sentinel:  #274 (line in Coconut source)
                    body = _coconut_match_set_name_body  #274 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #274 (line in Coconut source)
                    example = _coconut_match_set_name_example  #274 (line in Coconut source)
            if _coconut_match_check_3 and not ((defines)(example, "__{_coconut_format_0}__".format(_coconut_format_0=(name)))):  #274 (line in Coconut source)
                _coconut_match_check_3 = False  #274 (line in Coconut source)

            if _coconut_match_check_3:  #274 (line in Coconut source)

                    if TYPE_CHECKING:  #274 (line in Coconut source)
                        assert (defines)(example, "__{_coconut_format_0}__".format(_coconut_format_0=(name)))  #274 (line in Coconut source)
                    return _coconut_tail_call_of(method(example, "__{_coconut_format_0}__".format(_coconut_format_0=(name))))(body)  #274 (line in Coconut source)

        if not _coconut_match_check_3:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #275 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #275 (line in Coconut source)
            _coconut_match_set_name_body = _coconut_sentinel  #275 (line in Coconut source)
            if TYPE_CHECKING:  #275 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #275 (line in Coconut source)
                name = _coconut_sentinel  #275 (line in Coconut source)
                body = _coconut_sentinel  #275 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("name" not in _coconut_match_kwargs) and ("body" not in _coconut_match_kwargs):  #275 (line in Coconut source)
                if (isinstance)(_coconut_match_args[2], IO):  #275 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[0]  #275 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_args[1]  #275 (line in Coconut source)
                    if not _coconut_match_kwargs:  #275 (line in Coconut source)
                        _coconut_match_check_3 = True  #275 (line in Coconut source)
            if _coconut_match_check_3:  #275 (line in Coconut source)
                if _coconut_match_set_name_name is not _coconut_sentinel:  #275 (line in Coconut source)
                    name = _coconut_match_set_name_name  #275 (line in Coconut source)
                if _coconut_match_set_name_body is not _coconut_sentinel:  #275 (line in Coconut source)
                    body = _coconut_match_set_name_body  #275 (line in Coconut source)

            if _coconut_match_check_3:  #275 (line in Coconut source)

                    return _coconut_tail_call_of(getattr(_E, name))(lambda restore: asIO(body(_coconut_base_compose(asIO, (restore, 0, False)))))  #275 (line in Coconut source)

        if not _coconut_match_check_3:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #276 (line in Coconut source)
            _coconut_match_set_name_body = _coconut_sentinel  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #276 (line in Coconut source)
                body = _coconut_sentinel  #276 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("body" not in _coconut_match_kwargs):  #276 (line in Coconut source)
                if (isinstance)(_coconut_match_args[2], (STM, Left, Right)):  #276 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_args[1]  #276 (line in Coconut source)
                    if not _coconut_match_kwargs:  #276 (line in Coconut source)
                        _coconut_match_check_3 = True  #276 (line in Coconut source)
            if _coconut_match_check_3:  #276 (line in Coconut source)
                if _coconut_match_set_name_body is not _coconut_sentinel:  #276 (line in Coconut source)
                    body = _coconut_match_set_name_body  #276 (line in Coconut source)

            if _coconut_match_check_3:  #276 (line in Coconut source)

                    return _coconut_tail_call_of(body)(ident)  #276 (line in Coconut source)

        if not _coconut_match_check_3:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #277 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #277 (line in Coconut source)
            _coconut_match_set_name_body = _coconut_sentinel  #277 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #277 (line in Coconut source)
            if TYPE_CHECKING:  #277 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #277 (line in Coconut source)
                name = _coconut_sentinel  #277 (line in Coconut source)
                body = _coconut_sentinel  #277 (line in Coconut source)
                example = _coconut_sentinel  #277 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("body" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #277 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("body")  #277 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #277 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_32  #277 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_temp_33  #277 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_34  #277 (line in Coconut source)
                if not _coconut_match_kwargs:  #277 (line in Coconut source)
                    _coconut_match_check_3 = True  #277 (line in Coconut source)
            if _coconut_match_check_3:  #277 (line in Coconut source)
                if _coconut_match_set_name_name is not _coconut_sentinel:  #277 (line in Coconut source)
                    name = _coconut_match_set_name_name  #277 (line in Coconut source)
                if _coconut_match_set_name_body is not _coconut_sentinel:  #277 (line in Coconut source)
                    body = _coconut_match_set_name_body  #277 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #277 (line in Coconut source)
                    example = _coconut_match_set_name_example  #277 (line in Coconut source)
            if _coconut_match_check_3 and not ((defines)(example, "__controlT__")):  #277 (line in Coconut source)
                _coconut_match_check_3 = False  #277 (line in Coconut source)

            if _coconut_match_check_3:  #277 (line in Coconut source)

                    if TYPE_CHECKING:  #277 (line in Coconut source)
                        assert (defines)(example, "__controlT__")  #277 (line in Coconut source)
                    return _coconut_tail_call_of(_layer)(example, lambda run: ByType(name, _coconut_lambda_partial(_mask_at, name, lambda restore: run(body(lambda m: _layer(example, lambda run_there: restore(run_there(m))))))))  #278 (line in Coconut source)

        if not _coconut_match_check_3:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #281 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #281 (line in Coconut source)
            if TYPE_CHECKING:  #281 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #281 (line in Coconut source)
                example = _coconut_sentinel  #281 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #281 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_35  #281 (line in Coconut source)
                if not _coconut_match_kwargs:  #281 (line in Coconut source)
                    _coconut_match_check_3 = True  #281 (line in Coconut source)
            if _coconut_match_check_3:  #281 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #281 (line in Coconut source)
                    example = _coconut_match_set_name_example  #281 (line in Coconut source)

            if _coconut_match_check_3:  #281 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("MonadMask", example)  #281 (line in Coconut source)



        if _coconut_match_check_3 is False:  #272 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mask_at:', _coconut_match_args)  #272 (line in Coconut source)




@_coconut_tco  #284 (line in Coconut source)
def mask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> T.Any:  #284 (line in Coconut source)
    """
    mask :: MonadMask m => ((forall a. m a -> m a) -> m b) -> m b
    -- runs body with asynchronous exceptions deferred; body gets a restore
    --  function that runs an action with the masking state from outside
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("mask", _coconut_partial(_mask_at, "mask", body))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask)  #284 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def mask_(m: T.Any) -> T.Any:  #293 (line in Coconut source)
    """
    mask_ :: MonadMask m => m a -> m a
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda _: m)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask_)  #293 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def uninterruptibleMask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> T.Any:  #300 (line in Coconut source)
    """
    uninterruptibleMask :: MonadMask m => ((forall a. m a -> m a) -> m b) -> m b
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("uninterruptibleMask", _coconut_partial(_mask_at, "uninterruptibleMask", body))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask)  #300 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def uninterruptibleMask_(m: T.Any) -> T.Any:  #307 (line in Coconut source)
    """
    uninterruptibleMask_ :: MonadMask m => m a -> m a
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(uninterruptibleMask)(lambda _: m)  #311 (line in Coconut source)


# Brackets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask_)  #307 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #317 (line in Coconut source)
class _coconut_union_ExitCase(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #317 (line in Coconut source)
    """
    data ExitCase a = ExitCaseSuccess a | ExitCaseException SomeException | ExitCaseAbort
    -- how the use of a resource ended: ExitCaseAbort is for failures that
    --  aren't exceptions, such as throwE in an ExceptT
    """  #322 (line in Coconut source)
    __slots__ = ()  #317 (line in Coconut source)
    if TYPE_CHECKING:  #317 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ExitCase[_coconut.typing.Any]], ...]]'  #317 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExitCase[_coconut.typing.Any]]]'  #317 (line in Coconut source)
    else:  #317 (line in Coconut source)
        _coconut_union_variants = ('ExitCaseSuccess', 'ExitCaseException', 'ExitCaseAbort')  #317 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ExitCase'))(_coconut_union_ExitCase)  #317 (line in Coconut source)
if TYPE_CHECKING:  #323 (line in Coconut source)
    class _coconut_data_fields_ExitCaseSuccess(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #323 (line in Coconut source)
        __match_args__ = ('x',)  #323 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #323 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #323 (line in Coconut source)
        @_coconut.property  #323 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #323 (line in Coconut source)
            raise _coconut.NotImplementedError()  #323 (line in Coconut source)
else:  #323 (line in Coconut source)
    class _coconut_data_fields_ExitCaseSuccess(_coconut.typing.NamedTuple("ExitCaseSuccess", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #323 (line in Coconut source)
        __slots__ = ()  #323 (line in Coconut source)
class ExitCaseSuccess(_coconut_union_ExitCase[_coconut_typevar_A_0], _coconut_data_fields_ExitCaseSuccess[_coconut_typevar_A_0], _coconut.union_variant):  #323 (line in Coconut source)
    __slots__ = ()  #323 (line in Coconut source)
    _coconut_is_data = True  #323 (line in Coconut source)
    __match_args__ = ('x',)  #323 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #323 (line in Coconut source)
    def __eq__(self, other):  #323 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #323 (line in Coconut source)
    def __hash__(self):  #323 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #323 (line in Coconut source)
    if not TYPE_CHECKING:  #323 (line in Coconut source)
        x: _coconut_typevar_A_0  #323 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #323 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #323 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #323 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #323 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #323 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #323 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #323 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #323 (line in Coconut source)
if TYPE_CHECKING:  #324 (line in Coconut source)
    class _coconut_data_fields_ExitCaseException(_coconut.typing.Tuple['BaseException'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #324 (line in Coconut source)
        __match_args__ = ('exc',)  #324 (line in Coconut source)
        def __new__(cls, exc: 'BaseException') -> 'ExitCaseException[_coconut.typing.Any]':  #324 (line in Coconut source)
            raise _coconut.NotImplementedError()  #324 (line in Coconut source)
        @_coconut.property  #324 (line in Coconut source)
        def exc(self) -> 'BaseException':  #324 (line in Coconut source)
            raise _coconut.NotImplementedError()  #324 (line in Coconut source)
else:  #324 (line in Coconut source)
    class _coconut_data_fields_ExitCaseException(_coconut.typing.NamedTuple("ExitCaseException", [("exc", 'BaseException')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #324 (line in Coconut source)
        __slots__ = ()  #324 (line in Coconut source)
class ExitCaseException(_coconut_union_ExitCase[_coconut_typevar_A_0], _coconut_data_fields_ExitCaseException[_coconut_typevar_A_0], _coconut.union_variant):  #324 (line in Coconut source)
    __slots__ = ()  #324 (line in Coconut source)
    _coconut_is_data = True  #324 (line in Coconut source)
    __match_args__ = ('exc',)  #324 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #324 (line in Coconut source)
    def __eq__(self, other):  #324 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #324 (line in Coconut source)
    def __hash__(self):  #324 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #324 (line in Coconut source)
    if not TYPE_CHECKING:  #324 (line in Coconut source)
        exc: BaseException  #324 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #324 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #324 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #324 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #324 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #324 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exc,) = _coconut.data_field_getters(1)  #324 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #324 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exc',))  #324 (line in Coconut source)
class ExitCaseAbort(_coconut_union_ExitCase[_coconut_typevar_A_0], _coconut.collections.namedtuple("ExitCaseAbort", ()), _coconut.union_variant):  #325 (line in Coconut source)
    __slots__ = ()  #325 (line in Coconut source)
    _coconut_is_data = True  #325 (line in Coconut source)
    __match_args__ = ()  #325 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #325 (line in Coconut source)
    def __eq__(self, other):  #325 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #325 (line in Coconut source)
    def __hash__(self):  #325 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #325 (line in Coconut source)
    if not TYPE_CHECKING:  #325 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #325 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #325 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #325 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #325 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #325 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #325 (line in Coconut source)



if TYPE_CHECKING:  #317 (line in Coconut source)
    ExitCase = _coconut.typing.Union[ExitCaseSuccess[_coconut_typevar_A_0], ExitCaseException[_coconut_typevar_A_0], ExitCaseAbort[_coconut_typevar_A_0]]  #317 (line in Coconut source)
else:  #317 (line in Coconut source)
    _coconut_union_ExitCase.__union_variants__ = (ExitCaseSuccess, ExitCaseException, ExitCaseAbort)  #317 (line in Coconut source)
    _coconut_union_ExitCase.__union__ = _coconut_union_ExitCase  #317 (line in Coconut source)
    ExitCase = _coconut_union_ExitCase  #317 (line in Coconut source)

if TYPE_CHECKING:  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    def generalBracket(acquire: T.Any, release: _coconut.typing.Callable[[T.Any, ExitCase], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #328 (line in Coconut source)
        """
    generalBracket :: MonadMask m => m a -> (a -> ExitCase b -> m c) -> (a -> m b) -> m (b, c)
    -- acquires a resource, uses it, and then always releases it; release
    --  also gets how the use ended, and its result is returned too
    """  #328 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #328 (line in Coconut source)
else:  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    @_coconut_match_params('0 acquire, release, use', {"acquire": 'T.Any', "release": '_coconut.typing.Callable[[T.Any, ExitCase], T.Any]', "use": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #333 (line in Coconut source)
    def generalBracket(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #328 (line in Coconut source)
        """
    generalBracket :: MonadMask m => m a -> (a -> ExitCase b -> m c) -> (a -> m b) -> m (b, c)
    -- acquires a resource, uses it, and then always releases it; release
    --  also gets how the use ended, and its result is returned too
    """  #328 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #328 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #328 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #328 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #328 (line in Coconut source)
        if TYPE_CHECKING:  #328 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #328 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #328 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #328 (line in Coconut source)
        if not _coconut_match_check_4:  #335 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 3)) and (_coconut.isinstance(_coconut_match_args[0], ThrowM)):  #335 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #335 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #335 (line in Coconut source)
                if TYPE_CHECKING:  #335 (line in Coconut source)
                    exc = _coconut_sentinel  #335 (line in Coconut source)
                if _coconut_match_args_len == 3:  #335 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #335 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, ThrowM):  #335 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_match_temp_36, ThrowM, 'ThrowM', 1)  #335 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #335 (line in Coconut source)
                            _coconut_match_set_name_exc = _coconut_match_temp_37[0]  #335 (line in Coconut source)
                            if not _coconut_match_kwargs:  #335 (line in Coconut source)
                                _coconut_match_check_4 = True  #335 (line in Coconut source)
                if _coconut_match_check_4:  #335 (line in Coconut source)
                    if _coconut_match_set_name_exc is not _coconut_sentinel:  #335 (line in Coconut source)
                        exc = _coconut_match_set_name_exc  #335 (line in Coconut source)

            if _coconut_match_check_4:  #335 (line in Coconut source)

                    return _coconut_tail_call_of(throwM)(exc)  #335 (line in Coconut source)

        if not _coconut_match_check_4:  #336 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #336 (line in Coconut source)
            _coconut_match_set_name_acquire = _coconut_sentinel  #336 (line in Coconut source)
            _coconut_match_set_name_release = _coconut_sentinel  #336 (line in Coconut source)
            _coconut_match_set_name_use = _coconut_sentinel  #336 (line in Coconut source)
            if TYPE_CHECKING:  #336 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #336 (line in Coconut source)
                acquire = _coconut_sentinel  #336 (line in Coconut source)
                release = _coconut_sentinel  #336 (line in Coconut source)
                use = _coconut_sentinel  #336 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("acquire" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("use" in _coconut_match_kwargs)):  #336 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acquire")  #336 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("release")  #336 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("use")  #336 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_38, Polymorphic):  #336 (line in Coconut source)
                    _coconut_match_set_name_acquire = _coconut_match_temp_38  #336 (line in Coconut source)
                    _coconut_match_set_name_release = _coconut_match_temp_39  #336 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_match_temp_40  #336 (line in Coconut source)
                    if not _coconut_match_kwargs:  #336 (line in Coconut source)
                        _coconut_match_check_4 = True  #336 (line in Coconut source)
            if _coconut_match_check_4:  #336 (line in Coconut source)
                if _coconut_match_set_name_acquire is not _coconut_sentinel:  #336 (line in Coconut source)
                    acquire = _coconut_match_set_name_acquire  #336 (line in Coconut source)
                if _coconut_match_set_name_release is not _coconut_sentinel:  #336 (line in Coconut source)
                    release = _coconut_match_set_name_release  #336 (line in Coconut source)
                if _coconut_match_set_name_use is not _coconut_sentinel:  #336 (line in Coconut source)
                    use = _coconut_match_set_name_use  #336 (line in Coconut source)

            if _coconut_match_check_4:  #336 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(acquire, _coconut_complex_partial(generalBracket, {1: release, 2: use}, 3, ()))  #336 (line in Coconut source)

        if not _coconut_match_check_4:  #337 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #337 (line in Coconut source)
            _coconut_match_set_name_acquire = _coconut_sentinel  #337 (line in Coconut source)
            _coconut_match_set_name_release = _coconut_sentinel  #337 (line in Coconut source)
            _coconut_match_set_name_use = _coconut_sentinel  #337 (line in Coconut source)
            if TYPE_CHECKING:  #337 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #337 (line in Coconut source)
                acquire = _coconut_sentinel  #337 (line in Coconut source)
                release = _coconut_sentinel  #337 (line in Coconut source)
                use = _coconut_sentinel  #337 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("acquire" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("use" in _coconut_match_kwargs)):  #337 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acquire")  #337 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("release")  #337 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("use")  #337 (line in Coconut source)
                _coconut_match_set_name_acquire = _coconut_match_temp_41  #337 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_match_temp_42  #337 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_match_temp_43  #337 (line in Coconut source)
                if not _coconut_match_kwargs:  #337 (line in Coconut source)
                    _coconut_match_check_4 = True  #337 (line in Coconut source)
            if _coconut_match_check_4:  #337 (line in Coconut source)
                if _coconut_match_set_name_acquire is not _coconut_sentinel:  #337 (line in Coconut source)
                    acquire = _coconut_match_set_name_acquire  #337 (line in Coconut source)
                if _coconut_match_set_name_release is not _coconut_sentinel:  #337 (line in Coconut source)
                    release = _coconut_match_set_name_release  #337 (line in Coconut source)
                if _coconut_match_set_name_use is not _coconut_sentinel:  #337 (line in Coconut source)
                    use = _coconut_match_set_name_use  #337 (line in Coconut source)
            if _coconut_match_check_4 and not ((defines)(acquire, "__generalBracket__")):  #337 (line in Coconut source)
                _coconut_match_check_4 = False  #337 (line in Coconut source)

            if _coconut_match_check_4:  #337 (line in Coconut source)

                    if TYPE_CHECKING:  #337 (line in Coconut source)
                        assert (defines)(acquire, "__generalBracket__")  #337 (line in Coconut source)
                    return _coconut_tail_call_of(method(acquire, "__generalBracket__"))(release, use)  #338 (line in Coconut source)

        if not _coconut_match_check_4:  #339 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #339 (line in Coconut source)
            _coconut_match_set_name_acquire = _coconut_sentinel  #339 (line in Coconut source)
            _coconut_match_set_name_release = _coconut_sentinel  #339 (line in Coconut source)
            _coconut_match_set_name_use = _coconut_sentinel  #339 (line in Coconut source)
            if TYPE_CHECKING:  #339 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #339 (line in Coconut source)
                acquire = _coconut_sentinel  #339 (line in Coconut source)
                release = _coconut_sentinel  #339 (line in Coconut source)
                use = _coconut_sentinel  #339 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("acquire" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("use" in _coconut_match_kwargs)):  #339 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acquire")  #339 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("release")  #339 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("use")  #339 (line in Coconut source)
                _coconut_match_set_name_acquire = _coconut_match_temp_44  #339 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_match_temp_45  #339 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_match_temp_46  #339 (line in Coconut source)
                if not _coconut_match_kwargs:  #339 (line in Coconut source)
                    _coconut_match_check_4 = True  #339 (line in Coconut source)
            if _coconut_match_check_4:  #339 (line in Coconut source)
                if _coconut_match_set_name_acquire is not _coconut_sentinel:  #339 (line in Coconut source)
                    acquire = _coconut_match_set_name_acquire  #339 (line in Coconut source)
                if _coconut_match_set_name_release is not _coconut_sentinel:  #339 (line in Coconut source)
                    release = _coconut_match_set_name_release  #339 (line in Coconut source)
                if _coconut_match_set_name_use is not _coconut_sentinel:  #339 (line in Coconut source)
                    use = _coconut_match_set_name_use  #339 (line in Coconut source)
            if _coconut_match_check_4 and not ((isinstance)(acquire, (IO, STM, Left, Right)) or (defines)(acquire, "__catch__")):  #339 (line in Coconut source)
                _coconut_match_check_4 = False  #339 (line in Coconut source)

            if _coconut_match_check_4:  #339 (line in Coconut source)

                    if TYPE_CHECKING:  #339 (line in Coconut source)
                        assert (isinstance)(acquire, (IO, STM, Left, Right)) or (defines)(acquire, "__catch__")  #339 (line in Coconut source)
                    return _coconut_tail_call_of((asTypeOf))(mask(lambda restore: (bind)(acquire, (lambda x: (bind)(_exited(restore(use(x))), (lambda exited: (bind)(release(x, exited), _coconut_partial(_finish, exited))))))), acquire)  #340 (line in Coconut source)

        if not _coconut_match_check_4:  #343 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #343 (line in Coconut source)
            _coconut_match_set_name_acquire = _coconut_sentinel  #343 (line in Coconut source)
            _coconut_match_set_name_release = _coconut_sentinel  #343 (line in Coconut source)
            _coconut_match_set_name_use = _coconut_sentinel  #343 (line in Coconut source)
            if TYPE_CHECKING:  #343 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #343 (line in Coconut source)
                acquire = _coconut_sentinel  #343 (line in Coconut source)
                release = _coconut_sentinel  #343 (line in Coconut source)
                use = _coconut_sentinel  #343 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("acquire" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("use" in _coconut_match_kwargs)):  #343 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acquire")  #343 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("release")  #343 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("use")  #343 (line in Coconut source)
                _coconut_match_set_name_acquire = _coconut_match_temp_47  #343 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_match_temp_48  #343 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_match_temp_49  #343 (line in Coconut source)
                if not _coconut_match_kwargs:  #343 (line in Coconut source)
                    _coconut_match_check_4 = True  #343 (line in Coconut source)
            if _coconut_match_check_4:  #343 (line in Coconut source)
                if _coconut_match_set_name_acquire is not _coconut_sentinel:  #343 (line in Coconut source)
                    acquire = _coconut_match_set_name_acquire  #343 (line in Coconut source)
                if _coconut_match_set_name_release is not _coconut_sentinel:  #343 (line in Coconut source)
                    release = _coconut_match_set_name_release  #343 (line in Coconut source)
                if _coconut_match_set_name_use is not _coconut_sentinel:  #343 (line in Coconut source)
                    use = _coconut_match_set_name_use  #343 (line in Coconut source)
            if _coconut_match_check_4 and not ((defines)(acquire, "__controlT__")):  #343 (line in Coconut source)
                _coconut_match_check_4 = False  #343 (line in Coconut source)

            if _coconut_match_check_4:  #343 (line in Coconut source)

                    if TYPE_CHECKING:  #343 (line in Coconut source)
                        assert (defines)(acquire, "__controlT__")  #343 (line in Coconut source)
                    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #344 (line in Coconut source)
                        if TYPE_CHECKING:  #344 (line in Coconut source)
                            run = _coconut.typing.cast(_coconut.typing.Any, None)  #344 (line in Coconut source)
                        else:  #344 (line in Coconut source)
                            try: run = _coconut_lambda_locals_0['run'] if 'run' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #344 (line in Coconut source)
                            except _coconut.NameError: pass  #344 (line in Coconut source)
                        @_coconut_tco  #344 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #344 (line in Coconut source)
                        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #344 (line in Coconut source)
                            _coconut_match_check_5 = False  #344 (line in Coconut source)
                            _coconut_match_temp_50 = False  #344 (line in Coconut source)
                            _coconut_match_set_name_used = _coconut_sentinel  #344 (line in Coconut source)
                            _coconut_match_set_name_released = _coconut_sentinel  #344 (line in Coconut source)
                            if TYPE_CHECKING:  #344 (line in Coconut source)
                                used = _coconut_sentinel  #344 (line in Coconut source)
                                released = _coconut_sentinel  #344 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #344 (line in Coconut source)
                            if _coconut_match_first_arg is not _coconut_sentinel:  #344 (line in Coconut source)
                                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #344 (line in Coconut source)
                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #344 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #344 (line in Coconut source)
                                _coconut_match_temp_51 = _coconut_match_args[0]  #344 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_51, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_51, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_51) == 2):  #344 (line in Coconut source)
                                    _coconut_match_temp_50 = _coconut.isinstance(_coconut_match_temp_51, _coconut.str_like_types)  #344 (line in Coconut source)
                                    _coconut_match_set_name_used = _coconut_match_temp_51[0]  #344 (line in Coconut source)
                                    _coconut_match_set_name_released = _coconut_match_temp_51[1]  #344 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #344 (line in Coconut source)
                                        _coconut_match_check_5 = True  #344 (line in Coconut source)
                            if _coconut_match_check_5:  #344 (line in Coconut source)
                                if _coconut_match_set_name_used is not _coconut_sentinel:  #344 (line in Coconut source)
                                    used = _coconut_match_set_name_used  #344 (line in Coconut source)
                                if _coconut_match_set_name_released is not _coconut_sentinel:  #344 (line in Coconut source)
                                    released = _coconut_match_set_name_released  #344 (line in Coconut source)
                            if _coconut_match_check_5 and (_coconut_match_temp_50):  #344 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \') `bind` (def ((used, released)) => run(_finish_layer(acquire, _result(acquire, used), used, released))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #344 (line in Coconut source)
                            if _coconut_match_check_5 is False:  #344 (line in Coconut source)
                                raise _coconut_FunctionMatchError(') `bind` (def ((used, released)) => run(_finish_layer(acquire, _result(acquire, used), used, released))))', _coconut_match_args)  #344 (line in Coconut source)
                            return _coconut_tail_call_of(run)(_finish_layer(acquire, _result(acquire, used), used, released))  #344 (line in Coconut source)

                        return _coconut_lambda_0  #344 (line in Coconut source)
                    return _coconut_tail_call_of(_layer)(acquire, lambda run: (bind)(generalBracket(run(acquire), _coconut_partial(_release_layer, acquire, run, release), lambda acquired: run((bind)(_restored(acquire, acquired), use))), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: run, ))))))  #344 (line in Coconut source)

        if not _coconut_match_check_4:  #349 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #349 (line in Coconut source)
            _coconut_match_set_name_acquire = _coconut_sentinel  #349 (line in Coconut source)
            if TYPE_CHECKING:  #349 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #349 (line in Coconut source)
                acquire = _coconut_sentinel  #349 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("acquire" not in _coconut_match_kwargs):  #349 (line in Coconut source)
                _coconut_match_set_name_acquire = _coconut_match_args[0]  #349 (line in Coconut source)
                if not _coconut_match_kwargs:  #349 (line in Coconut source)
                    _coconut_match_check_4 = True  #349 (line in Coconut source)
            if _coconut_match_check_4:  #349 (line in Coconut source)
                if _coconut_match_set_name_acquire is not _coconut_sentinel:  #349 (line in Coconut source)
                    acquire = _coconut_match_set_name_acquire  #349 (line in Coconut source)

            if _coconut_match_check_4:  #349 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("MonadMask", acquire)  #349 (line in Coconut source)



        if _coconut_match_check_4 is False:  #328 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def generalBracket:', _coconut_match_args)  #328 (line in Coconut source)




@_coconut_tco  #352 (line in Coconut source)
def _exited(m: T.Any) -> T.Any:  #352 (line in Coconut source)
    """Runs m, returning how it ended instead of throwing."""  #353 (line in Coconut source)
    return _coconut_tail_call_of(_catch_all)(fmap(ExitCaseSuccess, m), _coconut_base_compose(ExitCaseException, (pure, 0, False)))  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exited)  #352 (line in Coconut source)


if TYPE_CHECKING:  #357 (line in Coconut source)
    @_coconut_tco  #357 (line in Coconut source)
    def _finish(exited: ExitCase, released: T.Any) -> T.Any:  #357 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #357 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(exited: ExitCase, released: T.Any) -> None:  #357 (line in Coconut source)
        if _coconut.isinstance(exited, ExitCaseSuccess) or _coconut.isinstance(exited, ExitCaseException) or _coconut.isinstance(exited, ExitCaseAbort):  #357 (line in Coconut source)
            pass  #357 (line in Coconut source)
        else:  #357 (line in Coconut source)
            _coconut.match_must_be_total(exited)  #357 (line in Coconut source)

else:  #357 (line in Coconut source)
    @_coconut_tco  #357 (line in Coconut source)
    @_coconut_match_params('1 exited, released', {"exited": 'ExitCase', "released": 'T.Any', "return": 'T.Any'})  #358 (line in Coconut source)
    def _finish(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #357 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #357 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #357 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #357 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #357 (line in Coconut source)
        if TYPE_CHECKING:  #357 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #357 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #357 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #357 (line in Coconut source)
        if not _coconut_match_check_6:  #359 (line in Coconut source)
            if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], ExitCaseSuccess)):  #359 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #359 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #359 (line in Coconut source)
                _coconut_match_set_name_released = _coconut_sentinel  #359 (line in Coconut source)
                if TYPE_CHECKING:  #359 (line in Coconut source)
                    x = _coconut_sentinel  #359 (line in Coconut source)
                    released = _coconut_sentinel  #359 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("released" in _coconut_match_kwargs)):  #359 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[0]  #359 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("released")  #359 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_52, ExitCaseSuccess):  #359 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_data_fields(_coconut_match_temp_52, ExitCaseSuccess, 'ExitCaseSuccess', 1)  #359 (line in Coconut source)
                        _coconut_match_set_name_released = _coconut_match_temp_53  #359 (line in Coconut source)
                        if _coconut_match_temp_54 is not None:  #359 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_54[0]  #359 (line in Coconut source)
                            if not _coconut_match_kwargs:  #359 (line in Coconut source)
                                _coconut_match_check_6 = True  #359 (line in Coconut source)
                if _coconut_match_check_6:  #359 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #359 (line in Coconut source)
                        x = _coconut_match_set_name_x  #359 (line in Coconut source)
                    if _coconut_match_set_name_released is not _coconut_sentinel:  #359 (line in Coconut source)
                        released = _coconut_match_set_name_released  #359 (line in Coconut source)

            if _coconut_match_check_6:  #359 (line in Coconut source)

                    return _coconut_tail_call_of(pure)((x, released))  #359 (line in Coconut source)

        if not _coconut_match_check_6:  #360 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[0], ExitCaseException)):  #360 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #360 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #360 (line in Coconut source)
                if TYPE_CHECKING:  #360 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #360 (line in Coconut source)
                    exc = _coconut_sentinel  #360 (line in Coconut source)
                if _coconut_match_args_len == 2:  #360 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[0]  #360 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_55, ExitCaseException):  #360 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_data_fields(_coconut_match_temp_55, ExitCaseException, 'ExitCaseException', 1)  #360 (line in Coconut source)
                        if _coconut_match_temp_56 is not None:  #360 (line in Coconut source)
                            _coconut_match_set_name_exc = _coconut_match_temp_56[0]  #360 (line in Coconut source)
                            if not _coconut_match_kwargs:  #360 (line in Coconut source)
                                _coconut_match_check_6 = True  #360 (line in Coconut source)
                if _coconut_match_check_6:  #360 (line in Coconut source)
                    if _coconut_match_set_name_exc is not _coconut_sentinel:  #360 (line in Coconut source)
                        exc = _coconut_match_set_name_exc  #360 (line in Coconut source)

            if _coconut_match_check_6:  #360 (line in Coconut source)

                    return _coconut_tail_call_of(throwM)(exc)  #360 (line in Coconut source)

        if not _coconut_match_check_6:  #361 (line in Coconut source)
            if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], ExitCaseAbort)):  #361 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #361 (line in Coconut source)
                _coconut_match_set_name_released = _coconut_sentinel  #361 (line in Coconut source)
                if TYPE_CHECKING:  #361 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #361 (line in Coconut source)
                    released = _coconut_sentinel  #361 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("released" in _coconut_match_kwargs)):  #361 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[0]  #361 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("released")  #361 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_57, ExitCaseAbort):  #361 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_57, ExitCaseAbort, 'ExitCaseAbort', 0)  #361 (line in Coconut source)
                        _coconut_match_set_name_released = _coconut_match_temp_58  #361 (line in Coconut source)
                        if _coconut_match_temp_59 is not None:  #361 (line in Coconut source)
                            if not _coconut_match_kwargs:  #361 (line in Coconut source)
                                _coconut_match_check_6 = True  #361 (line in Coconut source)
                if _coconut_match_check_6:  #361 (line in Coconut source)
                    if _coconut_match_set_name_released is not _coconut_sentinel:  #361 (line in Coconut source)
                        released = _coconut_match_set_name_released  #361 (line in Coconut source)

            if _coconut_match_check_6:  #361 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("MonadMask", released)  #361 (line in Coconut source)


# In a transformer, the inner monad's bracket sees the layer's states (what
#  run returns), where a use that succeeded there could still have failed in
#  this layer. The states thread through acquire, use, and release in turn.



        if _coconut_match_check_6 is False:  #357 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finish:', _coconut_match_args)  #357 (line in Coconut source)




if TYPE_CHECKING:  #369 (line in Coconut source)
    @_coconut_tco  #369 (line in Coconut source)
    def _release_layer(t: T.Any, run: T.Any, release: T.Any, acquired: T.Any, exited: ExitCase) -> T.Any:  #369 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #369 (line in Coconut source)
else:  #369 (line in Coconut source)
    @_coconut_tco  #369 (line in Coconut source)
    @_coconut_match_params('0 t, run, release, acquired, exited', {"t": 'T.Any', "run": 'T.Any', "release": 'T.Any', "acquired": 'T.Any', "exited": 'ExitCase', "return": 'T.Any'})  #370 (line in Coconut source)
    def _release_layer(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #369 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #369 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #369 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #369 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #369 (line in Coconut source)
        if TYPE_CHECKING:  #369 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #369 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #369 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #369 (line in Coconut source)
        if not _coconut_match_check_7:  #371 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #371 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #371 (line in Coconut source)
            _coconut_match_set_name_acquired = _coconut_sentinel  #371 (line in Coconut source)
            if TYPE_CHECKING:  #371 (line in Coconut source)
                t = _coconut_sentinel  #371 (line in Coconut source)
                acquired = _coconut_sentinel  #371 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("t" not in _coconut_match_kwargs) and ("acquired" not in _coconut_match_kwargs):  #371 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_args[0]  #371 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_match_args[3]  #371 (line in Coconut source)
                if not _coconut_match_kwargs:  #371 (line in Coconut source)
                    _coconut_match_check_7 = True  #371 (line in Coconut source)
            if _coconut_match_check_7:  #371 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #371 (line in Coconut source)
                    t = _coconut_match_set_name_t  #371 (line in Coconut source)
                if _coconut_match_set_name_acquired is not _coconut_sentinel:  #371 (line in Coconut source)
                    acquired = _coconut_match_set_name_acquired  #371 (line in Coconut source)
            if _coconut_match_check_7 and not (not _result(t, acquired)):  #371 (line in Coconut source)
                _coconut_match_check_7 = False  #371 (line in Coconut source)

            if _coconut_match_check_7:  #371 (line in Coconut source)

                    if TYPE_CHECKING:  #371 (line in Coconut source)
                        assert not _result(t, acquired)  #371 (line in Coconut source)
                    return _coconut_tail_call_of(pure)(acquired)  #371 (line in Coconut source)

        if not _coconut_match_check_7:  #372 (line in Coconut source)
            if not TYPE_CHECKING:  #372 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 5)  #372 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[4], ExitCaseSuccess)):  #372 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #372 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #372 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #372 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_sentinel  #372 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_sentinel  #372 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_sentinel  #372 (line in Coconut source)
                if TYPE_CHECKING:  #372 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #372 (line in Coconut source)
                    t = _coconut_sentinel  #372 (line in Coconut source)
                    run = _coconut_sentinel  #372 (line in Coconut source)
                    release = _coconut_sentinel  #372 (line in Coconut source)
                    acquired = _coconut_sentinel  #372 (line in Coconut source)
                    used = _coconut_sentinel  #372 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("t" not in _coconut_match_kwargs) and ("run" not in _coconut_match_kwargs) and ("release" not in _coconut_match_kwargs) and ("acquired" not in _coconut_match_kwargs):  #372 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_args[0]  #372 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_match_args[1]  #372 (line in Coconut source)
                    _coconut_match_set_name_release = _coconut_match_args[2]  #372 (line in Coconut source)
                    _coconut_match_set_name_acquired = _coconut_match_args[3]  #372 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[4]  #372 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_60, ExitCaseSuccess):  #372 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_data_fields(_coconut_match_temp_60, ExitCaseSuccess, 'ExitCaseSuccess', 1)  #372 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #372 (line in Coconut source)
                            _coconut_match_set_name_used = _coconut_match_temp_61[0]  #372 (line in Coconut source)
                            if not _coconut_match_kwargs:  #372 (line in Coconut source)
                                _coconut_match_check_7 = True  #372 (line in Coconut source)
                if _coconut_match_check_7:  #372 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #372 (line in Coconut source)
                        t = _coconut_match_set_name_t  #372 (line in Coconut source)
                    if _coconut_match_set_name_run is not _coconut_sentinel:  #372 (line in Coconut source)
                        run = _coconut_match_set_name_run  #372 (line in Coconut source)
                    if _coconut_match_set_name_release is not _coconut_sentinel:  #372 (line in Coconut source)
                        release = _coconut_match_set_name_release  #372 (line in Coconut source)
                    if _coconut_match_set_name_acquired is not _coconut_sentinel:  #372 (line in Coconut source)
                        acquired = _coconut_match_set_name_acquired  #372 (line in Coconut source)
                    if _coconut_match_set_name_used is not _coconut_sentinel:  #372 (line in Coconut source)
                        used = _coconut_match_set_name_used  #372 (line in Coconut source)
                if _coconut_match_check_7 and not (_result(t, used)):  #372 (line in Coconut source)
                    _coconut_match_check_7 = False  #372 (line in Coconut source)

            if _coconut_match_check_7:  #372 (line in Coconut source)

                    if TYPE_CHECKING:  #372 (line in Coconut source)
                        assert _result(t, used)  #372 (line in Coconut source)
                    return _coconut_tail_call_of(run)((bind)(_restored(t, used), (lambda x: release(_got(t, acquired), ExitCaseSuccess(x)))))  #373 (line in Coconut source)

        if not _coconut_match_check_7:  #374 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[4], ExitCaseSuccess)):  #374 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #374 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #374 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #374 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_sentinel  #374 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_sentinel  #374 (line in Coconut source)
                if TYPE_CHECKING:  #374 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #374 (line in Coconut source)
                    t = _coconut_sentinel  #374 (line in Coconut source)
                    run = _coconut_sentinel  #374 (line in Coconut source)
                    release = _coconut_sentinel  #374 (line in Coconut source)
                    acquired = _coconut_sentinel  #374 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("t" not in _coconut_match_kwargs) and ("run" not in _coconut_match_kwargs) and ("release" not in _coconut_match_kwargs) and ("acquired" not in _coconut_match_kwargs):  #374 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_args[0]  #374 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_match_args[1]  #374 (line in Coconut source)
                    _coconut_match_set_name_release = _coconut_match_args[2]  #374 (line in Coconut source)
                    _coconut_match_set_name_acquired = _coconut_match_args[3]  #374 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[4]  #374 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, ExitCaseSuccess):  #374 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_data_fields(_coconut_match_temp_62, ExitCaseSuccess, 'ExitCaseSuccess', 1)  #374 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #374 (line in Coconut source)
                            if not _coconut_match_kwargs:  #374 (line in Coconut source)
                                _coconut_match_check_7 = True  #374 (line in Coconut source)
                if _coconut_match_check_7:  #374 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #374 (line in Coconut source)
                        t = _coconut_match_set_name_t  #374 (line in Coconut source)
                    if _coconut_match_set_name_run is not _coconut_sentinel:  #374 (line in Coconut source)
                        run = _coconut_match_set_name_run  #374 (line in Coconut source)
                    if _coconut_match_set_name_release is not _coconut_sentinel:  #374 (line in Coconut source)
                        release = _coconut_match_set_name_release  #374 (line in Coconut source)
                    if _coconut_match_set_name_acquired is not _coconut_sentinel:  #374 (line in Coconut source)
                        acquired = _coconut_match_set_name_acquired  #374 (line in Coconut source)

            if _coconut_match_check_7:  #374 (line in Coconut source)

                    return _coconut_tail_call_of(run)((bind)(_restored(t, acquired), (lambda x: release(x, ExitCaseAbort()))))  #375 (line in Coconut source)

        if not _coconut_match_check_7:  #376 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #376 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #376 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #376 (line in Coconut source)
            _coconut_match_set_name_release = _coconut_sentinel  #376 (line in Coconut source)
            _coconut_match_set_name_acquired = _coconut_sentinel  #376 (line in Coconut source)
            _coconut_match_set_name_exited = _coconut_sentinel  #376 (line in Coconut source)
            if TYPE_CHECKING:  #376 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #376 (line in Coconut source)
                t = _coconut_sentinel  #376 (line in Coconut source)
                run = _coconut_sentinel  #376 (line in Coconut source)
                release = _coconut_sentinel  #376 (line in Coconut source)
                acquired = _coconut_sentinel  #376 (line in Coconut source)
                exited = _coconut_sentinel  #376 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("acquired" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("exited" in _coconut_match_kwargs)):  #376 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #376 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("run")  #376 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("release")  #376 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("acquired")  #376 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("exited")  #376 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_64  #376 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_65  #376 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_match_temp_66  #376 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_match_temp_67  #376 (line in Coconut source)
                _coconut_match_set_name_exited = _coconut_match_temp_68  #376 (line in Coconut source)
                if not _coconut_match_kwargs:  #376 (line in Coconut source)
                    _coconut_match_check_7 = True  #376 (line in Coconut source)
            if _coconut_match_check_7:  #376 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #376 (line in Coconut source)
                    t = _coconut_match_set_name_t  #376 (line in Coconut source)
                if _coconut_match_set_name_run is not _coconut_sentinel:  #376 (line in Coconut source)
                    run = _coconut_match_set_name_run  #376 (line in Coconut source)
                if _coconut_match_set_name_release is not _coconut_sentinel:  #376 (line in Coconut source)
                    release = _coconut_match_set_name_release  #376 (line in Coconut source)
                if _coconut_match_set_name_acquired is not _coconut_sentinel:  #376 (line in Coconut source)
                    acquired = _coconut_match_set_name_acquired  #376 (line in Coconut source)
                if _coconut_match_set_name_exited is not _coconut_sentinel:  #376 (line in Coconut source)
                    exited = _coconut_match_set_name_exited  #376 (line in Coconut source)

            if _coconut_match_check_7:  #376 (line in Coconut source)

                    return _coconut_tail_call_of(run)((bind)(_restored(t, acquired), (lambda x: release(x, exited))))  #376 (line in Coconut source)



        if _coconut_match_check_7 is False:  #369 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _release_layer:', _coconut_match_args)  #369 (line in Coconut source)




@_coconut_tco  #379 (line in Coconut source)
def _got(t: T.Any, state: T.Any) -> T.Any:  #379 (line in Coconut source)
    return _coconut_tail_call_of(fromJust)(_result(t, state))  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_got)  #379 (line in Coconut source)


if TYPE_CHECKING:  #382 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    def _finish_layer(t: T.Any, result: Maybe[T.Any], used: T.Any, released: T.Any) -> T.Any:  #382 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #382 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(t: T.Any, result: Maybe[T.Any], used: T.Any, released: T.Any) -> None:  #382 (line in Coconut source)
        if _coconut.isinstance(result, Just) or _coconut.isinstance(result, Nothing):  #382 (line in Coconut source)
            pass  #382 (line in Coconut source)
        else:  #382 (line in Coconut source)
            _coconut.match_must_be_total(result)  #382 (line in Coconut source)

else:  #382 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    @_coconut_match_params('2 t, result, used, released', {"t": 'T.Any', "result": 'Maybe[T.Any]', "used": 'T.Any', "released": 'T.Any', "return": 'T.Any'})  #383 (line in Coconut source)
    def _finish_layer(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #382 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #382 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #382 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #382 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #382 (line in Coconut source)
        if TYPE_CHECKING:  #382 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #382 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #382 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #382 (line in Coconut source)
        if not _coconut_match_check_8:  #384 (line in Coconut source)
            if TYPE_CHECKING or ((3 <= _coconut_match_args_len <= 4)) and (_coconut.isinstance(_coconut_match_args[1], Just)):  #384 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #384 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #384 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #384 (line in Coconut source)
                _coconut_match_set_name_released = _coconut_sentinel  #384 (line in Coconut source)
                if TYPE_CHECKING:  #384 (line in Coconut source)
                    t = _coconut_sentinel  #384 (line in Coconut source)
                    x = _coconut_sentinel  #384 (line in Coconut source)
                    released = _coconut_sentinel  #384 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("t" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("released" in _coconut_match_kwargs)):  #384 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_args[0]  #384 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[1]  #384 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("released")  #384 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_69, Just):  #384 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_69, Just, 'Just', 1)  #384 (line in Coconut source)
                        _coconut_match_set_name_released = _coconut_match_temp_70  #384 (line in Coconut source)
                        if _coconut_match_temp_71 is not None:  #384 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_71[0]  #384 (line in Coconut source)
                            if not _coconut_match_kwargs:  #384 (line in Coconut source)
                                _coconut_match_check_8 = True  #384 (line in Coconut source)
                if _coconut_match_check_8:  #384 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #384 (line in Coconut source)
                        t = _coconut_match_set_name_t  #384 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #384 (line in Coconut source)
                        x = _coconut_match_set_name_x  #384 (line in Coconut source)
                    if _coconut_match_set_name_released is not _coconut_sentinel:  #384 (line in Coconut source)
                        released = _coconut_match_set_name_released  #384 (line in Coconut source)

            if _coconut_match_check_8:  #384 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(lambda y: (x, y), _restored(t, released))  #384 (line in Coconut source)

        if not _coconut_match_check_8:  #385 (line in Coconut source)
            if TYPE_CHECKING or ((2 <= _coconut_match_args_len <= 4)) and (_coconut.isinstance(_coconut_match_args[1], Nothing)):  #385 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #385 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #385 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_sentinel  #385 (line in Coconut source)
                _coconut_match_set_name_released = _coconut_sentinel  #385 (line in Coconut source)
                if TYPE_CHECKING:  #385 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #385 (line in Coconut source)
                    t = _coconut_sentinel  #385 (line in Coconut source)
                    used = _coconut_sentinel  #385 (line in Coconut source)
                    released = _coconut_sentinel  #385 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("t" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("used" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("released" in _coconut_match_kwargs)):  #385 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_args[0]  #385 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[1]  #385 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("used")  #385 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("released")  #385 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_72, Nothing):  #385 (line in Coconut source)
                        _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_72, Nothing, 'Nothing', 0)  #385 (line in Coconut source)
                        _coconut_match_set_name_used = _coconut_match_temp_73  #385 (line in Coconut source)
                        _coconut_match_set_name_released = _coconut_match_temp_74  #385 (line in Coconut source)
                        if _coconut_match_temp_75 is not None:  #385 (line in Coconut source)
                            if not _coconut_match_kwargs:  #385 (line in Coconut source)
                                _coconut_match_check_8 = True  #385 (line in Coconut source)
                if _coconut_match_check_8:  #385 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #385 (line in Coconut source)
                        t = _coconut_match_set_name_t  #385 (line in Coconut source)
                    if _coconut_match_set_name_used is not _coconut_sentinel:  #385 (line in Coconut source)
                        used = _coconut_match_set_name_used  #385 (line in Coconut source)
                    if _coconut_match_set_name_released is not _coconut_sentinel:  #385 (line in Coconut source)
                        released = _coconut_match_set_name_released  #385 (line in Coconut source)

            if _coconut_match_check_8:  #385 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(_restored(t, released), (lambda _: _restored(t, used)))  #385 (line in Coconut source)



        if _coconut_match_check_8 is False:  #382 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finish_layer:', _coconut_match_args)  #382 (line in Coconut source)




@_coconut_tco  #388 (line in Coconut source)
def bracket(acquire: T.Any, release: _coconut.typing.Callable[[T.Any], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #388 (line in Coconut source)
    """
    bracket :: MonadMask m => m a -> (a -> m c) -> (a -> m b) -> m b
    -- releases what it acquires however the use ends
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), generalBracket(acquire, lambda x, _: release(x), use))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket)  #388 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def bracket_(before: T.Any, after: T.Any, m: T.Any) -> T.Any:  #396 (line in Coconut source)
    """
    bracket_ :: MonadMask m => m a -> m c -> m b -> m b
    """  #399 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(before, lambda _: after, lambda _: m)  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket_)  #396 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def finally_(m: T.Any, finalizer: T.Any) -> T.Any:  #403 (line in Coconut source)
    """
    finally :: MonadMask m => m a -> m b -> m a
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(bracket_)(pure(()), finalizer, m)  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finally_)  #403 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def bracketOnError(acquire: T.Any, release: _coconut.typing.Callable[[T.Any], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #410 (line in Coconut source)
    """
    bracketOnError :: MonadMask m => m a -> (a -> m c) -> (a -> m b) -> m b
    -- like bracket, but only releases if the use fails in some way
    """  #414 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), generalBracket(acquire, lambda x, exited: pure(()) if (isinstance)(exited, ExitCaseSuccess) else release(x), use))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketOnError)  #410 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def onError(m: T.Any, handler: T.Any) -> T.Any:  #420 (line in Coconut source)
    """
    onError :: MonadMask m => m a -> m b -> m a
    -- runs handler if m fails in any way (onException ignores failures that
    --  aren't exceptions, such as throwE in an ExceptT)
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of(bracketOnError)(pure(()), lambda _: handler, lambda _: m)  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onError)  #420 (line in Coconut source)


__all__ = ["MonadThrow", "throwM", "MonadCatch", "catch", "handle", "catchAll", "handleAll", "catchIOError", "handleIOError", "catchJust", "handleJust", "catchIf", "handleIf", "try_", "tryJust", "Handler", "catches", "onException", "MonadMask", "mask", "mask_", "uninterruptibleMask", "uninterruptibleMask_", "ExitCase", "ExitCaseSuccess", "ExitCaseException", "ExitCaseAbort", "generalBracket", "bracket", "bracket_", "finally_", "bracketOnError", "onError", "SomeException", "IOError", "toException", "fromException", "displayException"]  #429 (line in Coconut source)
