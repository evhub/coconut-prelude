#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x27dc9dc6

# Compiled with Coconut version 3.4.0-post_dev14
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
_coconut_header_info = ('3.4.0-post_dev14', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.base.classes import _is_plain_tuple  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.classes import noInstance  # (Pure is the name of a submodule)  #30 (line in Coconut source)
from prelude.base.io import IO  #44 (line in Coconut source)
from prelude.base.io import asIO  #44 (line in Coconut source)
from prelude.base.io import unIO  #44 (line in Coconut source)
from prelude.base.types import Left  #45 (line in Coconut source)
from prelude.base.types import Right  #45 (line in Coconut source)
from prelude.base.types import Maybe  #45 (line in Coconut source)
from prelude.base.types import Just  #45 (line in Coconut source)
from prelude.base.types import Nothing  #45 (line in Coconut source)
from prelude.base.types import nothing  #45 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #46 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #47 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  #47 (line in Coconut source)
from prelude.Control.Monad.STM import _catch as _catch_stm  #47 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _layer  #48 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _restored  #48 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _result  #48 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_catch  #48 (line in Coconut source)
import prelude.Control.Exception as _E  #49 (line in Coconut source)
from prelude.Control.Exception import SomeException  # NOQA (re-exported)  #50 (line in Coconut source)
from prelude.Control.Exception import IOError  # NOQA (re-exported)  #50 (line in Coconut source)
from prelude.Control.Exception import Handler  # NOQA (re-exported)  #50 (line in Coconut source)
from prelude.Control.Exception import toException  # NOQA (re-exported)  #50 (line in Coconut source)
from prelude.Control.Exception import fromException  # NOQA (re-exported)  #50 (line in Coconut source)
from prelude.Control.Exception import displayException  # NOQA (re-exported)  #50 (line in Coconut source)
from prelude.Control.Exception import _attempt  # NOQA (re-exported)  #50 (line in Coconut source)
from prelude.Control.Exception import _handled_type  # NOQA (re-exported)  #50 (line in Coconut source)


# The classes:


class MonadThrow(T.Protocol):  #65 (line in Coconut source)
    """
    class Monad m => MonadThrow m where
        throwM :: Exception e => e -> m a
    """  #69 (line in Coconut source)
    @staticmethod  #70 (line in Coconut source)
    def __throwM__(exc: BaseException, /) -> T.Any:  #71 (line in Coconut source)
        ...  #71 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #71 (line in Coconut source)

class MonadCatch(MonadThrow, T.Protocol):  #74 (line in Coconut source)
    """
    class MonadThrow m => MonadCatch m where
        catch :: Exception e => m a -> (e -> m a) -> m a
    """  #78 (line in Coconut source)
    def __catch__(self, handler: _coconut.typing.Callable[[BaseException], T.Any], /) -> T.Any:  #79 (line in Coconut source)
        ...  #79 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #79 (line in Coconut source)

class MonadMask(MonadCatch, T.Protocol):  #82 (line in Coconut source)
    """
    class MonadCatch m => MonadMask m where
        mask :: ((forall a. m a -> m a) -> m b) -> m b
        uninterruptibleMask :: ((forall a. m a -> m a) -> m b) -> m b
        generalBracket :: m a -> (a -> ExitCase b -> m c) -> (a -> m b) -> m (b, c)
    """  #88 (line in Coconut source)
    @staticmethod  #89 (line in Coconut source)
    def __mask__(body: T.Any, /) -> T.Any:  #90 (line in Coconut source)
        ...  #90 (line in Coconut source)


    @staticmethod  #92 (line in Coconut source)
    def __uninterruptibleMask__(body: T.Any, /) -> T.Any:  #93 (line in Coconut source)
        ...  #93 (line in Coconut source)


    def __generalBracket__(self, release: T.Any, use: T.Any, /) -> T.Any:  #95 (line in Coconut source)
        ...  #95 (line in Coconut source)


# Throwing:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #95 (line in Coconut source)

if TYPE_CHECKING:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def _throw_at(exc: BaseException, example: T.Any) -> T.Any:  #101 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    @_coconut_match_params('0 exc, example', {"exc": 'BaseException', "example": 'T.Any', "return": 'T.Any'})  #102 (line in Coconut source)
    def _throw_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #101 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

        if TYPE_CHECKING:  #101 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #101 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #101 (line in Coconut source)
        if not _coconut_match_check_0:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            if TYPE_CHECKING:  #103 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #103 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #103 (line in Coconut source)
                exc = _coconut_sentinel  #103 (line in Coconut source)
                example = _coconut_sentinel  #103 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #103 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #103 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_0  #103 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_1  #103 (line in Coconut source)
                if not _coconut_match_kwargs:  #103 (line in Coconut source)
                    _coconut_match_check_0 = True  #103 (line in Coconut source)
            if _coconut_match_check_0:  #103 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #103 (line in Coconut source)
                example = _coconut_match_set_name_example  #103 (line in Coconut source)
                if (defines)(example, "__throwM__"):  #103 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__throwM__"))(exc)  #103 (line in Coconut source)
                else:  #103 (line in Coconut source)
                    _coconut_match_check_0 = False  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #104 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #104 (line in Coconut source)
                exc = _coconut_sentinel  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("exc" not in _coconut_match_kwargs):  #104 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], IO):  #104 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_args[0]  #104 (line in Coconut source)
                    if not _coconut_match_kwargs:  #104 (line in Coconut source)
                        _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #104 (line in Coconut source)

                return _coconut_tail_call_of(_E.throwIO)(exc)  #104 (line in Coconut source)

        if not _coconut_match_check_0:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #105 (line in Coconut source)
            if TYPE_CHECKING:  #105 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #105 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #105 (line in Coconut source)
                exc = _coconut_sentinel  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("exc" not in _coconut_match_kwargs):  #105 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], STM):  #105 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_args[0]  #105 (line in Coconut source)
                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                        _coconut_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #105 (line in Coconut source)

                return _coconut_tail_call_of(throwSTM)(exc)  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #106 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #106 (line in Coconut source)
                exc = _coconut_sentinel  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("exc" not in _coconut_match_kwargs):  #106 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], (Left, Right)):  #106 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_args[0]  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #106 (line in Coconut source)

                return _coconut_tail_call_of(Left)(exc)  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #107 (line in Coconut source)
            if _coconut_match_args_len == 2:  #107 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], (Just, Nothing)):  #107 (line in Coconut source)
                    if not _coconut_match_kwargs:  #107 (line in Coconut source)
                        _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)

                return nothing  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #108 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #108 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #108 (line in Coconut source)
                exc = _coconut_sentinel  #108 (line in Coconut source)
                example = _coconut_sentinel  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #108 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #108 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_3):  #108 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_2  #108 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #108 (line in Coconut source)
                example = _coconut_match_set_name_example  #108 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(error=exc)  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #109 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #109 (line in Coconut source)
                exc = _coconut_sentinel  #109 (line in Coconut source)
                example = _coconut_sentinel  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #109 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #109 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_4  #109 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_5  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #109 (line in Coconut source)
                example = _coconut_match_set_name_example  #109 (line in Coconut source)
                if (defines)(example, "__lift__"):  #109 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(throwM(exc))  #109 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    _coconut_match_check_0 = False  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #110 (line in Coconut source)
                example = _coconut_sentinel  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #110 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_6  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                example = _coconut_match_set_name_example  #110 (line in Coconut source)
                if (isinstance)(example, list) or _is_plain_tuple(example):  #110 (line in Coconut source)

                    return _coconut_tail_call_of(type(example))()  #110 (line in Coconut source)
                else:  #110 (line in Coconut source)
                    _coconut_match_check_0 = False  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #111 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #111 (line in Coconut source)
                example = _coconut_sentinel  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #111 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_7  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                example = _coconut_match_set_name_example  #111 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadThrow", example)  #111 (line in Coconut source)



        if _coconut_match_check_0 is False:  #101 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _throw_at:', _coconut_match_args)  #101 (line in Coconut source)




class ThrowM(_coconut.collections.namedtuple("ThrowM", ('exc',)), Polymorphic):  #114 (line in Coconut source)
    """throwM(exc) before it knows what MonadThrow it's in."""  #115 (line in Coconut source)

    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('exc',)  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exc,) = _coconut.data_field_getters(1)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)

    @_coconut_tco  #117 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #117 (line in Coconut source)
        return _coconut_tail_call_of(_throw_at)(self.exc, example)  #117 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #119 (line in Coconut source)
        return self  #119 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #121 (line in Coconut source)
        return self  #121 (line in Coconut source)


    def __repr__(self) -> str:  #123 (line in Coconut source)
        return "throwM({_coconut_format_0!r})".format(_coconut_format_0=(self.exc))  #123 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #123 (line in Coconut source)

def throwM(exc: BaseException) -> T.Any:  #126 (line in Coconut source)
    """
    throwM :: (MonadThrow m, Exception e) => e -> m a
    """  #129 (line in Coconut source)
    return ThrowM(exc)  #130 (line in Coconut source)


# Catching:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwM)  #126 (line in Coconut source)


if TYPE_CHECKING:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def _catch_all(m: T.Any, handler: _coconut.typing.Callable[[BaseException], T.Any]) -> T.Any:  #136 (line in Coconut source)
        """Runs handler on any BaseException that m throws."""  #136 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    @_coconut_match_params('0 m, handler', {"m": 'T.Any', "handler": '_coconut.typing.Callable[[BaseException], T.Any]', "return": 'T.Any'})  #137 (line in Coconut source)
    def _catch_all(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)
        """Runs handler on any BaseException that m throws."""  #136 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #136 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

        if TYPE_CHECKING:  #136 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #136 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #136 (line in Coconut source)
        if not _coconut_match_check_1:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #139 (line in Coconut source)
            if TYPE_CHECKING:  #139 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #139 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #139 (line in Coconut source)
                exc = _coconut_sentinel  #139 (line in Coconut source)
                handler = _coconut_sentinel  #139 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #139 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ThrowM):  #139 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_8, ThrowM, 'ThrowM', 1)  #139 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_9  #139 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #139 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_10[0]  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_1 = True  #139 (line in Coconut source)
            if _coconut_match_check_1:  #139 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #139 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #139 (line in Coconut source)

                return _coconut_tail_call_of(handler)(exc)  #139 (line in Coconut source)

        if not _coconut_match_check_1:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #140 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #140 (line in Coconut source)
                m = _coconut_sentinel  #140 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #140 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _Pure):  #140 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #140 (line in Coconut source)
                    if not _coconut_match_kwargs:  #140 (line in Coconut source)
                        _coconut_match_check_1 = True  #140 (line in Coconut source)
            if _coconut_match_check_1:  #140 (line in Coconut source)
                m = _coconut_match_set_name_m  #140 (line in Coconut source)

                return m  #140 (line in Coconut source)

        if not _coconut_match_check_1:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #141 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #141 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #141 (line in Coconut source)
                m = _coconut_sentinel  #141 (line in Coconut source)
                handler = _coconut_sentinel  #141 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #141 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #141 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, Polymorphic):  #141 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_11  #141 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_12  #141 (line in Coconut source)
                    if not _coconut_match_kwargs:  #141 (line in Coconut source)
                        _coconut_match_check_1 = True  #141 (line in Coconut source)
            if _coconut_match_check_1:  #141 (line in Coconut source)
                m = _coconut_match_set_name_m  #141 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #141 (line in Coconut source)

                return _coconut_tail_call_of(Deferred)(m, _coconut_complex_partial(_catch_all, {1: handler}, 2, ()))  #141 (line in Coconut source)

        if not _coconut_match_check_1:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
            if TYPE_CHECKING:  #142 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #142 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #142 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #142 (line in Coconut source)
                m = _coconut_sentinel  #142 (line in Coconut source)
                handler = _coconut_sentinel  #142 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #142 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #142 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_13  #142 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_14  #142 (line in Coconut source)
                if not _coconut_match_kwargs:  #142 (line in Coconut source)
                    _coconut_match_check_1 = True  #142 (line in Coconut source)
            if _coconut_match_check_1:  #142 (line in Coconut source)
                m = _coconut_match_set_name_m  #142 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #142 (line in Coconut source)
                if (defines)(m, "__catch__"):  #142 (line in Coconut source)

                    return _coconut_tail_call_of(method(m, "__catch__"))(handler)  #142 (line in Coconut source)
                else:  #142 (line in Coconut source)
                    _coconut_match_check_1 = False  #142 (line in Coconut source)

        if not _coconut_match_check_1:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #143 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #143 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #143 (line in Coconut source)
                m = _coconut_sentinel  #143 (line in Coconut source)
                handler = _coconut_sentinel  #143 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #143 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #143 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, IO):  #143 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_15  #143 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_16  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_1 = True  #143 (line in Coconut source)
            if _coconut_match_check_1:  #143 (line in Coconut source)
                m = _coconut_match_set_name_m  #143 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #143 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: _attempt(m).handle(BaseException, _coconut_base_compose(handler, (asIO, 0, False), (unIO, 0, False))).unwrap())  #143 (line in Coconut source)

        if not _coconut_match_check_1:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #144 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #144 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #144 (line in Coconut source)
                m = _coconut_sentinel  #144 (line in Coconut source)
                handler = _coconut_sentinel  #144 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #144 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #144 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_17, STM):  #144 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_17  #144 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_18  #144 (line in Coconut source)
                    if not _coconut_match_kwargs:  #144 (line in Coconut source)
                        _coconut_match_check_1 = True  #144 (line in Coconut source)
            if _coconut_match_check_1:  #144 (line in Coconut source)
                m = _coconut_match_set_name_m  #144 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #144 (line in Coconut source)

                return _coconut_tail_call_of(STM)(_coconut_partial(_catch_stm, BaseException, m, handler))  #144 (line in Coconut source)

        if not _coconut_match_check_1:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #145 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #145 (line in Coconut source)
                m = _coconut_sentinel  #145 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #145 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Right):  #145 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #145 (line in Coconut source)
                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                        _coconut_match_check_1 = True  #145 (line in Coconut source)
            if _coconut_match_check_1:  #145 (line in Coconut source)
                m = _coconut_match_set_name_m  #145 (line in Coconut source)

                return m  #145 (line in Coconut source)

        if not _coconut_match_check_1:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #146 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #146 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #146 (line in Coconut source)
                exc = _coconut_sentinel  #146 (line in Coconut source)
                handler = _coconut_sentinel  #146 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #146 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Left):  #146 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, Left, 'Left', 1)  #146 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_20  #146 (line in Coconut source)
                    if (_coconut_match_temp_21 is not None) and ((isinstance)(_coconut_match_temp_21[0], BaseException)):  #146 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_21[0]  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_1 = True  #146 (line in Coconut source)
            if _coconut_match_check_1:  #146 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #146 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #146 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(handler(exc), Left(exc))  #146 (line in Coconut source)

        if not _coconut_match_check_1:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #147 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #147 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #147 (line in Coconut source)
                m = _coconut_sentinel  #147 (line in Coconut source)
                handler = _coconut_sentinel  #147 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #147 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #147 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_22  #147 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_23  #147 (line in Coconut source)
                if not _coconut_match_kwargs:  #147 (line in Coconut source)
                    _coconut_match_check_1 = True  #147 (line in Coconut source)
            if _coconut_match_check_1:  #147 (line in Coconut source)
                m = _coconut_match_set_name_m  #147 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #147 (line in Coconut source)
                if (defines)(m, "__controlT__"):  #147 (line in Coconut source)

                    return _coconut_tail_call_of(_lift_catch)(m, _catch_all, m, handler)  #147 (line in Coconut source)
                else:  #147 (line in Coconut source)
                    _coconut_match_check_1 = False  #147 (line in Coconut source)

        if not _coconut_match_check_1:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #148 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #148 (line in Coconut source)
                m = _coconut_sentinel  #148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #148 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #148 (line in Coconut source)
                if not _coconut_match_kwargs:  #148 (line in Coconut source)
                    _coconut_match_check_1 = True  #148 (line in Coconut source)
            if _coconut_match_check_1:  #148 (line in Coconut source)
                m = _coconut_match_set_name_m  #148 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadCatch", m)  #148 (line in Coconut source)



        if _coconut_match_check_1 is False:  #136 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _catch_all:', _coconut_match_args)  #136 (line in Coconut source)




@_coconut_tco  #151 (line in Coconut source)
def _catch_type(exc_type: T.Any, m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #151 (line in Coconut source)
    return _coconut_tail_call_of(_catch_all)(m, lambda exc: handler(exc) if (isinstance)(exc, exc_type) else throwM(exc))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch_type)  #151 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def catch(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #155 (line in Coconut source)
    """
    catch :: (MonadCatch m, Exception e) => m a -> (e -> m a) -> m a
    -- catches the exception type that handler's parameter is annotated with
    --  (any Exception if it isn't)
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(_handled_type(handler), m, handler)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catch)  #155 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def handle(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #164 (line in Coconut source)
    """
    handle :: (MonadCatch m, Exception e) => (e -> m a) -> m a -> m a
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(catch)(m, handler)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def catchAll(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #171 (line in Coconut source)
    """
    catchAll :: MonadCatch m => m a -> (SomeException -> m a) -> m a
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(SomeException, m, handler)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchAll)  #171 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def handleAll(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #178 (line in Coconut source)
    """
    handleAll :: MonadCatch m => (SomeException -> m a) -> m a -> m a
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(catchAll)(m, handler)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleAll)  #178 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def catchIOError(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #185 (line in Coconut source)
    """
    catchIOError :: MonadCatch m => m a -> (IOError -> m a) -> m a
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(OSError, m, handler)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchIOError)  #185 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def handleIOError(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #192 (line in Coconut source)
    """
    handleIOError :: MonadCatch m => (IOError -> m a) -> m a -> m a
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(catchIOError)(m, handler)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleIOError)  #192 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def catchJust(pred: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #199 (line in Coconut source)
    """
    catchJust :: (MonadCatch m, Exception e) => (e -> Maybe b) -> m a -> (b -> m a) -> m a
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(_handled_type(pred), m, lambda exc: _handle_just(pred(exc), handler, exc))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchJust)  #199 (line in Coconut source)


if TYPE_CHECKING:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    def _handle_just(selected: Maybe[T.Any], handler: _coconut.typing.Callable[[T.Any], T.Any], exc: BaseException) -> T.Any:  #206 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #206 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(selected: Maybe[T.Any], handler: _coconut.typing.Callable[[T.Any], T.Any], exc: BaseException) -> None:  #206 (line in Coconut source)
        if _coconut.isinstance(selected, Just) or _coconut.isinstance(selected, Nothing):  #206 (line in Coconut source)
            pass  #206 (line in Coconut source)
        else:  #206 (line in Coconut source)
            _coconut.match_must_be_total(selected)  #206 (line in Coconut source)

else:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    @_coconut_match_params('1 selected, handler, exc', {"selected": 'Maybe[T.Any]', "handler": '_coconut.typing.Callable[[T.Any], T.Any]', "exc": 'BaseException', "return": 'T.Any'})  #207 (line in Coconut source)
    def _handle_just(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

        if TYPE_CHECKING:  #206 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #206 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
        if not _coconut_match_check_2:  #208 (line in Coconut source)
            if TYPE_CHECKING:  #208 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #208 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #208 (line in Coconut source)
                b = _coconut_sentinel  #208 (line in Coconut source)
                handler = _coconut_sentinel  #208 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("handler" not in _coconut_match_kwargs):  #208 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #208 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_args[1]  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Just):  #208 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1)  #208 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #208 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_25[0]  #208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #208 (line in Coconut source)
                            _coconut_match_check_2 = True  #208 (line in Coconut source)
            if _coconut_match_check_2:  #208 (line in Coconut source)
                b = _coconut_match_set_name_b  #208 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #208 (line in Coconut source)

                return _coconut_tail_call_of(handler)(b)  #208 (line in Coconut source)

        if not _coconut_match_check_2:  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #209 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #209 (line in Coconut source)
                exc = _coconut_sentinel  #209 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("exc" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #209 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("exc")  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Nothing):  #209 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_26, Nothing, 'Nothing', 0)  #209 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_27  #209 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_2 = True  #209 (line in Coconut source)
            if _coconut_match_check_2:  #209 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #209 (line in Coconut source)

                return _coconut_tail_call_of(throwM)(exc)  #209 (line in Coconut source)



        if _coconut_match_check_2 is False:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _handle_just:', _coconut_match_args)  #206 (line in Coconut source)




@_coconut_tco  #212 (line in Coconut source)
def handleJust(pred: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #212 (line in Coconut source)
    """
    handleJust :: (MonadCatch m, Exception e) => (e -> Maybe b) -> (b -> m a) -> m a -> m a
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(pred, m, handler)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleJust)  #212 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def catchIf(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #219 (line in Coconut source)
    """
    catchIf :: (MonadCatch m, Exception e) => (e -> Bool) -> m a -> (e -> m a) -> m a
    -- e.g. catchIf(isDoesNotExistError, readFile(path), const(pure("")))
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(_handled_type(handler), m, lambda exc: handler(exc) if pred(exc) else throwM(exc))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchIf)  #219 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def handleIf(pred: _coconut.typing.Callable[[T.Any], bool], handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #227 (line in Coconut source)
    """
    handleIf :: (MonadCatch m, Exception e) => (e -> Bool) -> (e -> m a) -> m a -> m a
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(catchIf)(pred, m, handler)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleIf)  #227 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def try_(m: T.Any, exc_type: T.Any=Exception) -> T.Any:  #234 (line in Coconut source)
    """
    try :: (MonadCatch m, Exception e) => m a -> m (Either e a)
    -- catches exceptions of type exc_type (by default, any Exception)
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(exc_type, fmap(Right, m), _coconut_base_compose(Left, (pure, 0, False)))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #234 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def tryJust(pred: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], m: T.Any) -> T.Any:  #242 (line in Coconut source)
    """
    tryJust :: (MonadCatch m, Exception e) => (e -> Maybe b) -> m a -> m (Either b a)
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(pred, fmap(Right, m), _coconut_base_compose(Left, (pure, 0, False)))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryJust)  #242 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def catches(m: T.Any, handlers: _coconut.typing.Iterable[Handler[T.Any]]) -> T.Any:  #249 (line in Coconut source)
    """
    catches :: MonadCatch m => m a -> [Handler m a] -> m a
    -- handles an exception with the first handler that catches its type
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(_catch_all)(m, _coconut_partial(_first_handler, tuple(handlers)))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catches)  #249 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def _first_handler(handlers: T.Tuple[Handler[T.Any], ...], exc: BaseException) -> T.Any:  #257 (line in Coconut source)
    return _coconut_tail_call_of(next((h.handler for h in handlers if (isinstance)(exc, _handled_type(h.handler))), throwM))(exc)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_handler)  #257 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def onException(m: T.Any, handler: T.Any) -> T.Any:  #261 (line in Coconut source)
    """
    onException :: MonadCatch m => m a -> m b -> m a
    -- runs handler and rethrows if m throws an exception (but not if it
    --  fails in some other way: see onError)
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(_catch_all)(m, lambda exc: (seqM)(handler, throwM(exc)))  #267 (line in Coconut source)


# Masking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onException)  #261 (line in Coconut source)


if TYPE_CHECKING:  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    def _mask_at(name: str, body: T.Any, example: T.Any) -> T.Any:  #273 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #273 (line in Coconut source)
else:  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    @_coconut_match_params('0 name, body, example', {"name": 'str', "body": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #274 (line in Coconut source)
    def _mask_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #273 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #273 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #273 (line in Coconut source)

        if TYPE_CHECKING:  #273 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #273 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #273 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #273 (line in Coconut source)
        if not _coconut_match_check_3:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #275 (line in Coconut source)
            if TYPE_CHECKING:  #275 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #275 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #275 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #275 (line in Coconut source)
                name = _coconut_sentinel  #275 (line in Coconut source)
                body = _coconut_sentinel  #275 (line in Coconut source)
                example = _coconut_sentinel  #275 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("body" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #275 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("body")  #275 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #275 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_29  #275 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_temp_30  #275 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_31  #275 (line in Coconut source)
                if not _coconut_match_kwargs:  #275 (line in Coconut source)
                    _coconut_match_check_3 = True  #275 (line in Coconut source)
            if _coconut_match_check_3:  #275 (line in Coconut source)
                name = _coconut_match_set_name_name  #275 (line in Coconut source)
                body = _coconut_match_set_name_body  #275 (line in Coconut source)
                example = _coconut_match_set_name_example  #275 (line in Coconut source)
                if (defines)(example, "__{_coconut_format_0}__".format(_coconut_format_0=(name))):  #275 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__{_coconut_format_0}__".format(_coconut_format_0=(name))))(body)  #275 (line in Coconut source)
                else:  #275 (line in Coconut source)
                    _coconut_match_check_3 = False  #275 (line in Coconut source)

        if not _coconut_match_check_3:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #276 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #276 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #276 (line in Coconut source)
                name = _coconut_sentinel  #276 (line in Coconut source)
                body = _coconut_sentinel  #276 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("name" not in _coconut_match_kwargs) and ("body" not in _coconut_match_kwargs):  #276 (line in Coconut source)
                if (isinstance)(_coconut_match_args[2], IO):  #276 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[0]  #276 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_args[1]  #276 (line in Coconut source)
                    if not _coconut_match_kwargs:  #276 (line in Coconut source)
                        _coconut_match_check_3 = True  #276 (line in Coconut source)
            if _coconut_match_check_3:  #276 (line in Coconut source)
                name = _coconut_match_set_name_name  #276 (line in Coconut source)
                body = _coconut_match_set_name_body  #276 (line in Coconut source)

                return _coconut_tail_call_of(getattr(_E, name))(lambda restore: asIO(body(_coconut_base_compose(asIO, (restore, 0, False)))))  #276 (line in Coconut source)

        if not _coconut_match_check_3:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #277 (line in Coconut source)
            if TYPE_CHECKING:  #277 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #277 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #277 (line in Coconut source)
                body = _coconut_sentinel  #277 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("body" not in _coconut_match_kwargs):  #277 (line in Coconut source)
                if (isinstance)(_coconut_match_args[2], (STM, Left, Right)):  #277 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_args[1]  #277 (line in Coconut source)
                    if not _coconut_match_kwargs:  #277 (line in Coconut source)
                        _coconut_match_check_3 = True  #277 (line in Coconut source)
            if _coconut_match_check_3:  #277 (line in Coconut source)
                body = _coconut_match_set_name_body  #277 (line in Coconut source)

                return _coconut_tail_call_of(body)(ident)  #277 (line in Coconut source)

        if not _coconut_match_check_3:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #278 (line in Coconut source)
            if TYPE_CHECKING:  #278 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #278 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #278 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #278 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #278 (line in Coconut source)
                name = _coconut_sentinel  #278 (line in Coconut source)
                body = _coconut_sentinel  #278 (line in Coconut source)
                example = _coconut_sentinel  #278 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("body" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #278 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("body")  #278 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #278 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_32  #278 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_temp_33  #278 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_34  #278 (line in Coconut source)
                if not _coconut_match_kwargs:  #278 (line in Coconut source)
                    _coconut_match_check_3 = True  #278 (line in Coconut source)
            if _coconut_match_check_3:  #278 (line in Coconut source)
                name = _coconut_match_set_name_name  #278 (line in Coconut source)
                body = _coconut_match_set_name_body  #278 (line in Coconut source)
                example = _coconut_match_set_name_example  #278 (line in Coconut source)
                if (defines)(example, "__controlT__"):  #278 (line in Coconut source)

                    return _coconut_tail_call_of(_layer)(example, lambda run: ByType(name, _coconut_lambda_partial(_mask_at, name, lambda restore: run(body(lambda m: _layer(example, lambda run_there: restore(run_there(m))))))))  #279 (line in Coconut source)
                else:  #278 (line in Coconut source)
                    _coconut_match_check_3 = False  #278 (line in Coconut source)

        if not _coconut_match_check_3:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #282 (line in Coconut source)
            if TYPE_CHECKING:  #282 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #282 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #282 (line in Coconut source)
                example = _coconut_sentinel  #282 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #282 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #282 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_35  #282 (line in Coconut source)
                if not _coconut_match_kwargs:  #282 (line in Coconut source)
                    _coconut_match_check_3 = True  #282 (line in Coconut source)
            if _coconut_match_check_3:  #282 (line in Coconut source)
                example = _coconut_match_set_name_example  #282 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadMask", example)  #282 (line in Coconut source)



        if _coconut_match_check_3 is False:  #273 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mask_at:', _coconut_match_args)  #273 (line in Coconut source)




@_coconut_tco  #285 (line in Coconut source)
def mask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> T.Any:  #285 (line in Coconut source)
    """
    mask :: MonadMask m => ((forall a. m a -> m a) -> m b) -> m b
    -- runs body with asynchronous exceptions deferred; body gets a restore
    --  function that runs an action with the masking state from outside
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("mask", _coconut_partial(_mask_at, "mask", body))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask)  #285 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def mask_(m: T.Any) -> T.Any:  #294 (line in Coconut source)
    """
    mask_ :: MonadMask m => m a -> m a
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda _: m)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask_)  #294 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def uninterruptibleMask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> T.Any:  #301 (line in Coconut source)
    """
    uninterruptibleMask :: MonadMask m => ((forall a. m a -> m a) -> m b) -> m b
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("uninterruptibleMask", _coconut_partial(_mask_at, "uninterruptibleMask", body))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask)  #301 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def uninterruptibleMask_(m: T.Any) -> T.Any:  #308 (line in Coconut source)
    """
    uninterruptibleMask_ :: MonadMask m => m a -> m a
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(uninterruptibleMask)(lambda _: m)  #312 (line in Coconut source)


# Brackets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask_)  #308 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #318 (line in Coconut source)
class _coconut_union_ExitCase(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #318 (line in Coconut source)
    """
    data ExitCase a = ExitCaseSuccess a | ExitCaseException SomeException | ExitCaseAbort
    -- how the use of a resource ended: ExitCaseAbort is for failures that
    --  aren't exceptions, such as throwE in an ExceptT
    """  #323 (line in Coconut source)
    __slots__ = ()  #318 (line in Coconut source)
    if TYPE_CHECKING:  #318 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ExitCase[_coconut.typing.Any]], ...]]'  #318 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExitCase[_coconut.typing.Any]]]'  #318 (line in Coconut source)
    else:  #318 (line in Coconut source)
        _coconut_union_variants = ('ExitCaseSuccess', 'ExitCaseException', 'ExitCaseAbort')  #318 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ExitCase'))(_coconut_union_ExitCase)  #318 (line in Coconut source)
if TYPE_CHECKING:  #324 (line in Coconut source)
    class _coconut_data_fields_ExitCaseSuccess(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #324 (line in Coconut source)
        __match_args__ = ('x',)  #324 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #324 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #324 (line in Coconut source)
        @_coconut.property  #324 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #324 (line in Coconut source)
            raise _coconut.NotImplementedError()  #324 (line in Coconut source)
else:  #324 (line in Coconut source)
    class _coconut_data_fields_ExitCaseSuccess(_coconut.typing.NamedTuple("ExitCaseSuccess", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #324 (line in Coconut source)
        __slots__ = ()  #324 (line in Coconut source)
class ExitCaseSuccess(_coconut_union_ExitCase[_coconut_typevar_A_0], _coconut_data_fields_ExitCaseSuccess[_coconut_typevar_A_0], _coconut.union_variant):  #324 (line in Coconut source)
    __slots__ = ()  #324 (line in Coconut source)
    _coconut_is_data = True  #324 (line in Coconut source)
    __match_args__ = ('x',)  #324 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #324 (line in Coconut source)
    def __eq__(self, other):  #324 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #324 (line in Coconut source)
    def __hash__(self):  #324 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #324 (line in Coconut source)
    if not TYPE_CHECKING:  #324 (line in Coconut source)
        x: _coconut_typevar_A_0  #324 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #324 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #324 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #324 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #324 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #324 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #324 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #324 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #324 (line in Coconut source)
if TYPE_CHECKING:  #325 (line in Coconut source)
    class _coconut_data_fields_ExitCaseException(_coconut.typing.Tuple['BaseException'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #325 (line in Coconut source)
        __match_args__ = ('exc',)  #325 (line in Coconut source)
        def __new__(cls, exc: 'BaseException') -> 'ExitCaseException[_coconut.typing.Any]':  #325 (line in Coconut source)
            raise _coconut.NotImplementedError()  #325 (line in Coconut source)
        @_coconut.property  #325 (line in Coconut source)
        def exc(self) -> 'BaseException':  #325 (line in Coconut source)
            raise _coconut.NotImplementedError()  #325 (line in Coconut source)
else:  #325 (line in Coconut source)
    class _coconut_data_fields_ExitCaseException(_coconut.typing.NamedTuple("ExitCaseException", [("exc", 'BaseException')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #325 (line in Coconut source)
        __slots__ = ()  #325 (line in Coconut source)
class ExitCaseException(_coconut_union_ExitCase[_coconut_typevar_A_0], _coconut_data_fields_ExitCaseException[_coconut_typevar_A_0], _coconut.union_variant):  #325 (line in Coconut source)
    __slots__ = ()  #325 (line in Coconut source)
    _coconut_is_data = True  #325 (line in Coconut source)
    __match_args__ = ('exc',)  #325 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #325 (line in Coconut source)
    def __eq__(self, other):  #325 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #325 (line in Coconut source)
    def __hash__(self):  #325 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #325 (line in Coconut source)
    if not TYPE_CHECKING:  #325 (line in Coconut source)
        exc: BaseException  #325 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #325 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #325 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #325 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #325 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #325 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exc,) = _coconut.data_field_getters(1)  #325 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #325 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exc',))  #325 (line in Coconut source)
class ExitCaseAbort(_coconut_union_ExitCase[_coconut_typevar_A_0], _coconut.collections.namedtuple("ExitCaseAbort", ()), _coconut.union_variant):  #326 (line in Coconut source)
    __slots__ = ()  #326 (line in Coconut source)
    _coconut_is_data = True  #326 (line in Coconut source)
    __match_args__ = ()  #326 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #326 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #326 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #326 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #326 (line in Coconut source)
    def __eq__(self, other):  #326 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #326 (line in Coconut source)
    def __hash__(self):  #326 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #326 (line in Coconut source)
    if not TYPE_CHECKING:  #326 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #326 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #326 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #326 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #326 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #326 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #326 (line in Coconut source)



if TYPE_CHECKING:  #318 (line in Coconut source)
    ExitCase = _coconut.typing.Union[ExitCaseSuccess[_coconut_typevar_A_0], ExitCaseException[_coconut_typevar_A_0], ExitCaseAbort[_coconut_typevar_A_0]]  #318 (line in Coconut source)
else:  #318 (line in Coconut source)
    _coconut_union_ExitCase.__union_variants__ = (ExitCaseSuccess, ExitCaseException, ExitCaseAbort)  #318 (line in Coconut source)
    _coconut_union_ExitCase.__union__ = _coconut_union_ExitCase  #318 (line in Coconut source)
    ExitCase = _coconut_union_ExitCase  #318 (line in Coconut source)

if TYPE_CHECKING:  #329 (line in Coconut source)
    @_coconut_tco  #329 (line in Coconut source)
    def generalBracket(acquire: T.Any, release: _coconut.typing.Callable[[T.Any, ExitCase], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #329 (line in Coconut source)
        """
    generalBracket :: MonadMask m => m a -> (a -> ExitCase b -> m c) -> (a -> m b) -> m (b, c)
    -- acquires a resource, uses it, and then always releases it; release
    --  also gets how the use ended, and its result is returned too
    """  #329 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #329 (line in Coconut source)
else:  #329 (line in Coconut source)
    @_coconut_tco  #329 (line in Coconut source)
    @_coconut_match_params('0 acquire, release, use', {"acquire": 'T.Any', "release": '_coconut.typing.Callable[[T.Any, ExitCase], T.Any]', "use": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #334 (line in Coconut source)
    def generalBracket(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #329 (line in Coconut source)
        """
    generalBracket :: MonadMask m => m a -> (a -> ExitCase b -> m c) -> (a -> m b) -> m (b, c)
    -- acquires a resource, uses it, and then always releases it; release
    --  also gets how the use ended, and its result is returned too
    """  #329 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #329 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #329 (line in Coconut source)

        if TYPE_CHECKING:  #329 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #329 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #329 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #329 (line in Coconut source)
        if not _coconut_match_check_4:  #336 (line in Coconut source)
            if TYPE_CHECKING:  #336 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #336 (line in Coconut source)
                exc = _coconut_sentinel  #336 (line in Coconut source)
            if _coconut_match_args_len == 3:  #336 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #336 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, ThrowM):  #336 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_match_temp_36, ThrowM, 'ThrowM', 1)  #336 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #336 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_37[0]  #336 (line in Coconut source)
                        if not _coconut_match_kwargs:  #336 (line in Coconut source)
                            _coconut_match_check_4 = True  #336 (line in Coconut source)
            if _coconut_match_check_4:  #336 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #336 (line in Coconut source)

                return _coconut_tail_call_of(throwM)(exc)  #336 (line in Coconut source)

        if not _coconut_match_check_4:  #337 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #337 (line in Coconut source)
            if TYPE_CHECKING:  #337 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #337 (line in Coconut source)
                _coconut_match_set_name_acquire = _coconut_sentinel  #337 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_sentinel  #337 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_sentinel  #337 (line in Coconut source)
                acquire = _coconut_sentinel  #337 (line in Coconut source)
                release = _coconut_sentinel  #337 (line in Coconut source)
                use = _coconut_sentinel  #337 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("acquire" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("use" in _coconut_match_kwargs)):  #337 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acquire")  #337 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("release")  #337 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("use")  #337 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_38, Polymorphic):  #337 (line in Coconut source)
                    _coconut_match_set_name_acquire = _coconut_match_temp_38  #337 (line in Coconut source)
                    _coconut_match_set_name_release = _coconut_match_temp_39  #337 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_match_temp_40  #337 (line in Coconut source)
                    if not _coconut_match_kwargs:  #337 (line in Coconut source)
                        _coconut_match_check_4 = True  #337 (line in Coconut source)
            if _coconut_match_check_4:  #337 (line in Coconut source)
                acquire = _coconut_match_set_name_acquire  #337 (line in Coconut source)
                release = _coconut_match_set_name_release  #337 (line in Coconut source)
                use = _coconut_match_set_name_use  #337 (line in Coconut source)

                return _coconut_tail_call_of(Deferred)(acquire, _coconut_complex_partial(generalBracket, {1: release, 2: use}, 3, ()))  #337 (line in Coconut source)

        if not _coconut_match_check_4:  #338 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #338 (line in Coconut source)
            if TYPE_CHECKING:  #338 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #338 (line in Coconut source)
                _coconut_match_set_name_acquire = _coconut_sentinel  #338 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_sentinel  #338 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_sentinel  #338 (line in Coconut source)
                acquire = _coconut_sentinel  #338 (line in Coconut source)
                release = _coconut_sentinel  #338 (line in Coconut source)
                use = _coconut_sentinel  #338 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("acquire" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("use" in _coconut_match_kwargs)):  #338 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acquire")  #338 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("release")  #338 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("use")  #338 (line in Coconut source)
                _coconut_match_set_name_acquire = _coconut_match_temp_41  #338 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_match_temp_42  #338 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_match_temp_43  #338 (line in Coconut source)
                if not _coconut_match_kwargs:  #338 (line in Coconut source)
                    _coconut_match_check_4 = True  #338 (line in Coconut source)
            if _coconut_match_check_4:  #338 (line in Coconut source)
                acquire = _coconut_match_set_name_acquire  #338 (line in Coconut source)
                release = _coconut_match_set_name_release  #338 (line in Coconut source)
                use = _coconut_match_set_name_use  #338 (line in Coconut source)
                if (defines)(acquire, "__generalBracket__"):  #338 (line in Coconut source)

                    return _coconut_tail_call_of(method(acquire, "__generalBracket__"))(release, use)  #339 (line in Coconut source)
                else:  #338 (line in Coconut source)
                    _coconut_match_check_4 = False  #338 (line in Coconut source)

        if not _coconut_match_check_4:  #340 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #340 (line in Coconut source)
            if TYPE_CHECKING:  #340 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #340 (line in Coconut source)
                _coconut_match_set_name_acquire = _coconut_sentinel  #340 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_sentinel  #340 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_sentinel  #340 (line in Coconut source)
                acquire = _coconut_sentinel  #340 (line in Coconut source)
                release = _coconut_sentinel  #340 (line in Coconut source)
                use = _coconut_sentinel  #340 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("acquire" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("use" in _coconut_match_kwargs)):  #340 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acquire")  #340 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("release")  #340 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("use")  #340 (line in Coconut source)
                _coconut_match_set_name_acquire = _coconut_match_temp_44  #340 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_match_temp_45  #340 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_match_temp_46  #340 (line in Coconut source)
                if not _coconut_match_kwargs:  #340 (line in Coconut source)
                    _coconut_match_check_4 = True  #340 (line in Coconut source)
            if _coconut_match_check_4:  #340 (line in Coconut source)
                acquire = _coconut_match_set_name_acquire  #340 (line in Coconut source)
                release = _coconut_match_set_name_release  #340 (line in Coconut source)
                use = _coconut_match_set_name_use  #340 (line in Coconut source)
                if (isinstance)(acquire, (IO, STM, Left, Right)) or (defines)(acquire, "__catch__"):  #340 (line in Coconut source)

                    return _coconut_tail_call_of((asTypeOf))(mask(lambda restore: (bind)(acquire, (lambda x: (bind)(_exited(restore(use(x))), (lambda exited: (bind)(release(x, exited), _coconut_partial(_finish, exited))))))), acquire)  #341 (line in Coconut source)
                else:  #340 (line in Coconut source)
                    _coconut_match_check_4 = False  #340 (line in Coconut source)

        if not _coconut_match_check_4:  #344 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #344 (line in Coconut source)
            if TYPE_CHECKING:  #344 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #344 (line in Coconut source)
                _coconut_match_set_name_acquire = _coconut_sentinel  #344 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_sentinel  #344 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_sentinel  #344 (line in Coconut source)
                acquire = _coconut_sentinel  #344 (line in Coconut source)
                release = _coconut_sentinel  #344 (line in Coconut source)
                use = _coconut_sentinel  #344 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("acquire" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("use" in _coconut_match_kwargs)):  #344 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acquire")  #344 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("release")  #344 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("use")  #344 (line in Coconut source)
                _coconut_match_set_name_acquire = _coconut_match_temp_47  #344 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_match_temp_48  #344 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_match_temp_49  #344 (line in Coconut source)
                if not _coconut_match_kwargs:  #344 (line in Coconut source)
                    _coconut_match_check_4 = True  #344 (line in Coconut source)
            if _coconut_match_check_4:  #344 (line in Coconut source)
                acquire = _coconut_match_set_name_acquire  #344 (line in Coconut source)
                release = _coconut_match_set_name_release  #344 (line in Coconut source)
                use = _coconut_match_set_name_use  #344 (line in Coconut source)
                if (defines)(acquire, "__controlT__"):  #344 (line in Coconut source)

                    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #345 (line in Coconut source)
                        if TYPE_CHECKING:  #345 (line in Coconut source)
                            run = _coconut.typing.cast(_coconut.typing.Any, None)  #345 (line in Coconut source)
                        else:  #345 (line in Coconut source)
                            try: run = _coconut_lambda_locals_0['run'] if 'run' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #345 (line in Coconut source)
                            except _coconut.NameError: pass  #345 (line in Coconut source)
                        @_coconut_tco  #345 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #345 (line in Coconut source)
                        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #345 (line in Coconut source)
                            _coconut_match_check_5 = False  #345 (line in Coconut source)
                            if TYPE_CHECKING:  #345 (line in Coconut source)
                                _coconut_match_set_name_used = _coconut_sentinel  #345 (line in Coconut source)
                                _coconut_match_set_name_released = _coconut_sentinel  #345 (line in Coconut source)
                                used = _coconut_sentinel  #345 (line in Coconut source)
                                released = _coconut_sentinel  #345 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #345 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #345 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #345 (line in Coconut source)
                                _coconut_match_temp_50 = _coconut_match_args[0]  #345 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_50, _coconut.list) or _coconut.isinstance(_coconut_match_temp_50, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_50) == 2):  #345 (line in Coconut source)
                                    _coconut_match_set_name_used = _coconut_match_temp_50[0]  #345 (line in Coconut source)
                                    _coconut_match_set_name_released = _coconut_match_temp_50[1]  #345 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #345 (line in Coconut source)
                                        _coconut_match_check_5 = True  #345 (line in Coconut source)
                            if _coconut_match_check_5:  #345 (line in Coconut source)
                                used = _coconut_match_set_name_used  #345 (line in Coconut source)
                                released = _coconut_match_set_name_released  #345 (line in Coconut source)
                            if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_50, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_50, _coconut.str_like_types)):  #345 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \') `bind` (def ((used, released)) => run(_finish_layer(acquire, _result(acquire, used), used, released))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #345 (line in Coconut source)
                            if _coconut_match_check_5 is False:  #345 (line in Coconut source)
                                raise _coconut_FunctionMatchError(') `bind` (def ((used, released)) => run(_finish_layer(acquire, _result(acquire, used), used, released))))', _coconut_match_args)  #345 (line in Coconut source)
                            return _coconut_tail_call_of(run)(_finish_layer(acquire, _result(acquire, used), used, released))  #345 (line in Coconut source)

                        return _coconut_lambda_0  #345 (line in Coconut source)
                    return _coconut_tail_call_of(_layer)(acquire, lambda run: (bind)(generalBracket(run(acquire), _coconut_partial(_release_layer, acquire, run, release), lambda acquired: run((bind)(_restored(acquire, acquired), use))), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: run, ))))))  #345 (line in Coconut source)
                else:  #344 (line in Coconut source)
                    _coconut_match_check_4 = False  #344 (line in Coconut source)

        if not _coconut_match_check_4:  #350 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #350 (line in Coconut source)
            if TYPE_CHECKING:  #350 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #350 (line in Coconut source)
                _coconut_match_set_name_acquire = _coconut_sentinel  #350 (line in Coconut source)
                acquire = _coconut_sentinel  #350 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("acquire" not in _coconut_match_kwargs):  #350 (line in Coconut source)
                _coconut_match_set_name_acquire = _coconut_match_args[0]  #350 (line in Coconut source)
                if not _coconut_match_kwargs:  #350 (line in Coconut source)
                    _coconut_match_check_4 = True  #350 (line in Coconut source)
            if _coconut_match_check_4:  #350 (line in Coconut source)
                acquire = _coconut_match_set_name_acquire  #350 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadMask", acquire)  #350 (line in Coconut source)



        if _coconut_match_check_4 is False:  #329 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def generalBracket:', _coconut_match_args)  #329 (line in Coconut source)




@_coconut_tco  #353 (line in Coconut source)
def _exited(m: T.Any) -> T.Any:  #353 (line in Coconut source)
    """Runs m, returning how it ended instead of throwing."""  #354 (line in Coconut source)
    return _coconut_tail_call_of(_catch_all)(fmap(ExitCaseSuccess, m), _coconut_base_compose(ExitCaseException, (pure, 0, False)))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exited)  #353 (line in Coconut source)


if TYPE_CHECKING:  #358 (line in Coconut source)
    @_coconut_tco  #358 (line in Coconut source)
    def _finish(exited: ExitCase, released: T.Any) -> T.Any:  #358 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #358 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(exited: ExitCase, released: T.Any) -> None:  #358 (line in Coconut source)
        if _coconut.isinstance(exited, ExitCaseSuccess) or _coconut.isinstance(exited, ExitCaseException) or _coconut.isinstance(exited, ExitCaseAbort):  #358 (line in Coconut source)
            pass  #358 (line in Coconut source)
        else:  #358 (line in Coconut source)
            _coconut.match_must_be_total(exited)  #358 (line in Coconut source)

else:  #358 (line in Coconut source)
    @_coconut_tco  #358 (line in Coconut source)
    @_coconut_match_params('1 exited, released', {"exited": 'ExitCase', "released": 'T.Any', "return": 'T.Any'})  #359 (line in Coconut source)
    def _finish(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #358 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #358 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #358 (line in Coconut source)

        if TYPE_CHECKING:  #358 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #358 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #358 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #358 (line in Coconut source)
        if not _coconut_match_check_6:  #360 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #360 (line in Coconut source)
            if TYPE_CHECKING:  #360 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #360 (line in Coconut source)
                _coconut_match_set_name_released = _coconut_sentinel  #360 (line in Coconut source)
                x = _coconut_sentinel  #360 (line in Coconut source)
                released = _coconut_sentinel  #360 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("released" in _coconut_match_kwargs)):  #360 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #360 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("released")  #360 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, ExitCaseSuccess):  #360 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is ExitCaseSuccess and _coconut.len(_coconut_match_temp_51) == 1 else _coconut_match_data_fields(_coconut_match_temp_51, ExitCaseSuccess, 'ExitCaseSuccess', 1)  #360 (line in Coconut source)
                    _coconut_match_set_name_released = _coconut_match_temp_52  #360 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #360 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_53[0]  #360 (line in Coconut source)
                        if not _coconut_match_kwargs:  #360 (line in Coconut source)
                            _coconut_match_check_6 = True  #360 (line in Coconut source)
            if _coconut_match_check_6:  #360 (line in Coconut source)
                x = _coconut_match_set_name_x  #360 (line in Coconut source)
                released = _coconut_match_set_name_released  #360 (line in Coconut source)

                return _coconut_tail_call_of(pure)((x, released))  #360 (line in Coconut source)

        if not _coconut_match_check_6:  #361 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #361 (line in Coconut source)
            if TYPE_CHECKING:  #361 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #361 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #361 (line in Coconut source)
                exc = _coconut_sentinel  #361 (line in Coconut source)
            if _coconut_match_args_len == 2:  #361 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #361 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, ExitCaseException):  #361 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is ExitCaseException and _coconut.len(_coconut_match_temp_54) == 1 else _coconut_match_data_fields(_coconut_match_temp_54, ExitCaseException, 'ExitCaseException', 1)  #361 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #361 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_55[0]  #361 (line in Coconut source)
                        if not _coconut_match_kwargs:  #361 (line in Coconut source)
                            _coconut_match_check_6 = True  #361 (line in Coconut source)
            if _coconut_match_check_6:  #361 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #361 (line in Coconut source)

                return _coconut_tail_call_of(throwM)(exc)  #361 (line in Coconut source)

        if not _coconut_match_check_6:  #362 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #362 (line in Coconut source)
            if TYPE_CHECKING:  #362 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #362 (line in Coconut source)
                _coconut_match_set_name_released = _coconut_sentinel  #362 (line in Coconut source)
                released = _coconut_sentinel  #362 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("released" in _coconut_match_kwargs)):  #362 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #362 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("released")  #362 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, ExitCaseAbort):  #362 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is ExitCaseAbort and _coconut.len(_coconut_match_temp_56) == 0 else _coconut_match_data_fields(_coconut_match_temp_56, ExitCaseAbort, 'ExitCaseAbort', 0)  #362 (line in Coconut source)
                    _coconut_match_set_name_released = _coconut_match_temp_57  #362 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #362 (line in Coconut source)
                        if not _coconut_match_kwargs:  #362 (line in Coconut source)
                            _coconut_match_check_6 = True  #362 (line in Coconut source)
            if _coconut_match_check_6:  #362 (line in Coconut source)
                released = _coconut_match_set_name_released  #362 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadMask", released)  #362 (line in Coconut source)


# In a transformer, the inner monad's bracket sees the layer's states (what
#  run returns), where a use that succeeded there could still have failed in
#  this layer. The states thread through acquire, use, and release in turn.



        if _coconut_match_check_6 is False:  #358 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finish:', _coconut_match_args)  #358 (line in Coconut source)




if TYPE_CHECKING:  #370 (line in Coconut source)
    @_coconut_tco  #370 (line in Coconut source)
    def _release_layer(t: T.Any, run: T.Any, release: T.Any, acquired: T.Any, exited: ExitCase) -> T.Any:  #370 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #370 (line in Coconut source)
else:  #370 (line in Coconut source)
    @_coconut_tco  #370 (line in Coconut source)
    @_coconut_match_params('0 t, run, release, acquired, exited', {"t": 'T.Any', "run": 'T.Any', "release": 'T.Any', "acquired": 'T.Any', "exited": 'ExitCase', "return": 'T.Any'})  #371 (line in Coconut source)
    def _release_layer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #370 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #370 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #370 (line in Coconut source)

        if TYPE_CHECKING:  #370 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #370 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #370 (line in Coconut source)
        if not _coconut_match_check_7:  #372 (line in Coconut source)
            if TYPE_CHECKING:  #372 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #372 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_sentinel  #372 (line in Coconut source)
                t = _coconut_sentinel  #372 (line in Coconut source)
                acquired = _coconut_sentinel  #372 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("t" not in _coconut_match_kwargs) and ("acquired" not in _coconut_match_kwargs):  #372 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_args[0]  #372 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_match_args[3]  #372 (line in Coconut source)
                if not _coconut_match_kwargs:  #372 (line in Coconut source)
                    _coconut_match_check_7 = True  #372 (line in Coconut source)
            if _coconut_match_check_7:  #372 (line in Coconut source)
                t = _coconut_match_set_name_t  #372 (line in Coconut source)
                acquired = _coconut_match_set_name_acquired  #372 (line in Coconut source)
                if not _result(t, acquired):  #372 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(acquired)  #372 (line in Coconut source)
                else:  #372 (line in Coconut source)
                    _coconut_match_check_7 = False  #372 (line in Coconut source)

        if not _coconut_match_check_7:  #373 (line in Coconut source)
            if TYPE_CHECKING:  #373 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #373 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #373 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #373 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_sentinel  #373 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_sentinel  #373 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_sentinel  #373 (line in Coconut source)
                t = _coconut_sentinel  #373 (line in Coconut source)
                run = _coconut_sentinel  #373 (line in Coconut source)
                release = _coconut_sentinel  #373 (line in Coconut source)
                acquired = _coconut_sentinel  #373 (line in Coconut source)
                used = _coconut_sentinel  #373 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("t" not in _coconut_match_kwargs) and ("run" not in _coconut_match_kwargs) and ("release" not in _coconut_match_kwargs) and ("acquired" not in _coconut_match_kwargs):  #373 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_args[0]  #373 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[1]  #373 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_match_args[2]  #373 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_match_args[3]  #373 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[4]  #373 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, ExitCaseSuccess):  #373 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is ExitCaseSuccess and _coconut.len(_coconut_match_temp_59) == 1 else _coconut_match_data_fields(_coconut_match_temp_59, ExitCaseSuccess, 'ExitCaseSuccess', 1)  #373 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #373 (line in Coconut source)
                        _coconut_match_set_name_used = _coconut_match_temp_60[0]  #373 (line in Coconut source)
                        if not _coconut_match_kwargs:  #373 (line in Coconut source)
                            _coconut_match_check_7 = True  #373 (line in Coconut source)
            if _coconut_match_check_7:  #373 (line in Coconut source)
                t = _coconut_match_set_name_t  #373 (line in Coconut source)
                run = _coconut_match_set_name_run  #373 (line in Coconut source)
                release = _coconut_match_set_name_release  #373 (line in Coconut source)
                acquired = _coconut_match_set_name_acquired  #373 (line in Coconut source)
                used = _coconut_match_set_name_used  #373 (line in Coconut source)
                if _result(t, used):  #373 (line in Coconut source)

                    return _coconut_tail_call_of(run)((bind)(_restored(t, used), (lambda x: release(_got(t, acquired), ExitCaseSuccess(x)))))  #374 (line in Coconut source)
                else:  #373 (line in Coconut source)
                    _coconut_match_check_7 = False  #373 (line in Coconut source)

        if not _coconut_match_check_7:  #375 (line in Coconut source)
            if TYPE_CHECKING:  #375 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #375 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #375 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #375 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_sentinel  #375 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_sentinel  #375 (line in Coconut source)
                t = _coconut_sentinel  #375 (line in Coconut source)
                run = _coconut_sentinel  #375 (line in Coconut source)
                release = _coconut_sentinel  #375 (line in Coconut source)
                acquired = _coconut_sentinel  #375 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("t" not in _coconut_match_kwargs) and ("run" not in _coconut_match_kwargs) and ("release" not in _coconut_match_kwargs) and ("acquired" not in _coconut_match_kwargs):  #375 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_args[0]  #375 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[1]  #375 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_match_args[2]  #375 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_match_args[3]  #375 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[4]  #375 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, ExitCaseSuccess):  #375 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is ExitCaseSuccess and _coconut.len(_coconut_match_temp_61) == 1 else _coconut_match_data_fields(_coconut_match_temp_61, ExitCaseSuccess, 'ExitCaseSuccess', 1)  #375 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #375 (line in Coconut source)
                        if not _coconut_match_kwargs:  #375 (line in Coconut source)
                            _coconut_match_check_7 = True  #375 (line in Coconut source)
            if _coconut_match_check_7:  #375 (line in Coconut source)
                t = _coconut_match_set_name_t  #375 (line in Coconut source)
                run = _coconut_match_set_name_run  #375 (line in Coconut source)
                release = _coconut_match_set_name_release  #375 (line in Coconut source)
                acquired = _coconut_match_set_name_acquired  #375 (line in Coconut source)

                return _coconut_tail_call_of(run)((bind)(_restored(t, acquired), (lambda x: release(x, ExitCaseAbort()))))  #376 (line in Coconut source)

        if not _coconut_match_check_7:  #377 (line in Coconut source)
            if TYPE_CHECKING:  #377 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #377 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #377 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #377 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_sentinel  #377 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_sentinel  #377 (line in Coconut source)
                _coconut_match_set_name_exited = _coconut_sentinel  #377 (line in Coconut source)
                t = _coconut_sentinel  #377 (line in Coconut source)
                run = _coconut_sentinel  #377 (line in Coconut source)
                release = _coconut_sentinel  #377 (line in Coconut source)
                acquired = _coconut_sentinel  #377 (line in Coconut source)
                exited = _coconut_sentinel  #377 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("acquired" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("exited" in _coconut_match_kwargs)):  #377 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #377 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("run")  #377 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("release")  #377 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("acquired")  #377 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("exited")  #377 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_63  #377 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_64  #377 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_match_temp_65  #377 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_match_temp_66  #377 (line in Coconut source)
                _coconut_match_set_name_exited = _coconut_match_temp_67  #377 (line in Coconut source)
                if not _coconut_match_kwargs:  #377 (line in Coconut source)
                    _coconut_match_check_7 = True  #377 (line in Coconut source)
            if _coconut_match_check_7:  #377 (line in Coconut source)
                t = _coconut_match_set_name_t  #377 (line in Coconut source)
                run = _coconut_match_set_name_run  #377 (line in Coconut source)
                release = _coconut_match_set_name_release  #377 (line in Coconut source)
                acquired = _coconut_match_set_name_acquired  #377 (line in Coconut source)
                exited = _coconut_match_set_name_exited  #377 (line in Coconut source)

                return _coconut_tail_call_of(run)((bind)(_restored(t, acquired), (lambda x: release(x, exited))))  #377 (line in Coconut source)



        if _coconut_match_check_7 is False:  #370 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _release_layer:', _coconut_match_args)  #370 (line in Coconut source)




@_coconut_tco  #380 (line in Coconut source)
def _got(t: T.Any, state: T.Any) -> T.Any:  #380 (line in Coconut source)
    return _coconut_tail_call_of(fromJust)(_result(t, state))  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_got)  #380 (line in Coconut source)


if TYPE_CHECKING:  #383 (line in Coconut source)
    @_coconut_tco  #383 (line in Coconut source)
    def _finish_layer(t: T.Any, result: Maybe[T.Any], used: T.Any, released: T.Any) -> T.Any:  #383 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #383 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(t: T.Any, result: Maybe[T.Any], used: T.Any, released: T.Any) -> None:  #383 (line in Coconut source)
        if _coconut.isinstance(result, Just) or _coconut.isinstance(result, Nothing):  #383 (line in Coconut source)
            pass  #383 (line in Coconut source)
        else:  #383 (line in Coconut source)
            _coconut.match_must_be_total(result)  #383 (line in Coconut source)

else:  #383 (line in Coconut source)
    @_coconut_tco  #383 (line in Coconut source)
    @_coconut_match_params('2 t, result, used, released', {"t": 'T.Any', "result": 'Maybe[T.Any]', "used": 'T.Any', "released": 'T.Any', "return": 'T.Any'})  #384 (line in Coconut source)
    def _finish_layer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #383 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #383 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #383 (line in Coconut source)

        if TYPE_CHECKING:  #383 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #383 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #383 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #383 (line in Coconut source)
        if not _coconut_match_check_8:  #385 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #385 (line in Coconut source)
            if TYPE_CHECKING:  #385 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #385 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #385 (line in Coconut source)
                _coconut_match_set_name_released = _coconut_sentinel  #385 (line in Coconut source)
                t = _coconut_sentinel  #385 (line in Coconut source)
                x = _coconut_sentinel  #385 (line in Coconut source)
                released = _coconut_sentinel  #385 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("t" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("released" in _coconut_match_kwargs)):  #385 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_args[0]  #385 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1]  #385 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("released")  #385 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, Just):  #385 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_68, Just, 'Just', 1)  #385 (line in Coconut source)
                    _coconut_match_set_name_released = _coconut_match_temp_69  #385 (line in Coconut source)
                    if _coconut_match_temp_70 is not None:  #385 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_70[0]  #385 (line in Coconut source)
                        if not _coconut_match_kwargs:  #385 (line in Coconut source)
                            _coconut_match_check_8 = True  #385 (line in Coconut source)
            if _coconut_match_check_8:  #385 (line in Coconut source)
                t = _coconut_match_set_name_t  #385 (line in Coconut source)
                x = _coconut_match_set_name_x  #385 (line in Coconut source)
                released = _coconut_match_set_name_released  #385 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(lambda y: (x, y), _restored(t, released))  #385 (line in Coconut source)

        if not _coconut_match_check_8:  #386 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #386 (line in Coconut source)
            if TYPE_CHECKING:  #386 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #386 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #386 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_sentinel  #386 (line in Coconut source)
                _coconut_match_set_name_released = _coconut_sentinel  #386 (line in Coconut source)
                t = _coconut_sentinel  #386 (line in Coconut source)
                used = _coconut_sentinel  #386 (line in Coconut source)
                released = _coconut_sentinel  #386 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("t" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("used" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("released" in _coconut_match_kwargs)):  #386 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_args[0]  #386 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1]  #386 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("used")  #386 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("released")  #386 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_71, Nothing):  #386 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_fields(_coconut_match_temp_71, Nothing, 'Nothing', 0)  #386 (line in Coconut source)
                    _coconut_match_set_name_used = _coconut_match_temp_72  #386 (line in Coconut source)
                    _coconut_match_set_name_released = _coconut_match_temp_73  #386 (line in Coconut source)
                    if _coconut_match_temp_74 is not None:  #386 (line in Coconut source)
                        if not _coconut_match_kwargs:  #386 (line in Coconut source)
                            _coconut_match_check_8 = True  #386 (line in Coconut source)
            if _coconut_match_check_8:  #386 (line in Coconut source)
                t = _coconut_match_set_name_t  #386 (line in Coconut source)
                used = _coconut_match_set_name_used  #386 (line in Coconut source)
                released = _coconut_match_set_name_released  #386 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_restored(t, released), (lambda _: _restored(t, used)))  #386 (line in Coconut source)



        if _coconut_match_check_8 is False:  #383 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finish_layer:', _coconut_match_args)  #383 (line in Coconut source)




@_coconut_tco  #389 (line in Coconut source)
def bracket(acquire: T.Any, release: _coconut.typing.Callable[[T.Any], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #389 (line in Coconut source)
    """
    bracket :: MonadMask m => m a -> (a -> m c) -> (a -> m b) -> m b
    -- releases what it acquires however the use ends
    """  #393 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), generalBracket(acquire, lambda x, _: release(x), use))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket)  #389 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def bracket_(before: T.Any, after: T.Any, m: T.Any) -> T.Any:  #397 (line in Coconut source)
    """
    bracket_ :: MonadMask m => m a -> m c -> m b -> m b
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(before, lambda _: after, lambda _: m)  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket_)  #397 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def finally_(m: T.Any, finalizer: T.Any) -> T.Any:  #404 (line in Coconut source)
    """
    finally :: MonadMask m => m a -> m b -> m a
    """  #407 (line in Coconut source)
    return _coconut_tail_call_of(bracket_)(pure(()), finalizer, m)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finally_)  #404 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def bracketOnError(acquire: T.Any, release: _coconut.typing.Callable[[T.Any], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #411 (line in Coconut source)
    """
    bracketOnError :: MonadMask m => m a -> (a -> m c) -> (a -> m b) -> m b
    -- like bracket, but only releases if the use fails in some way
    """  #415 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), generalBracket(acquire, lambda x, exited: pure(()) if (isinstance)(exited, ExitCaseSuccess) else release(x), use))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketOnError)  #411 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def onError(m: T.Any, handler: T.Any) -> T.Any:  #421 (line in Coconut source)
    """
    onError :: MonadMask m => m a -> m b -> m a
    -- runs handler if m fails in any way (onException ignores failures that
    --  aren't exceptions, such as throwE in an ExceptT)
    """  #426 (line in Coconut source)
    return _coconut_tail_call_of(bracketOnError)(pure(()), lambda _: handler, lambda _: m)  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onError)  #421 (line in Coconut source)


__all__ = ["MonadThrow", "throwM", "MonadCatch", "catch", "handle", "catchAll", "handleAll", "catchIOError", "handleIOError", "catchJust", "handleJust", "catchIf", "handleIf", "try_", "tryJust", "Handler", "catches", "onException", "MonadMask", "mask", "mask_", "uninterruptibleMask", "uninterruptibleMask_", "ExitCase", "ExitCaseSuccess", "ExitCaseException", "ExitCaseAbort", "generalBracket", "bracket", "bracket_", "finally_", "bracketOnError", "onError", "SomeException", "IOError", "toException", "fromException", "displayException"]  #430 (line in Coconut source)
