#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x796c838a

# Compiled with Coconut version 3.4.0-post_dev34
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
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
from prelude.base.classes import Generalizable  # (Pure is the name of a submodule)  #30 (line in Coconut source)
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
from prelude.base.io import IO  #45 (line in Coconut source)
from prelude.base.io import asIO  #45 (line in Coconut source)
from prelude.base.io import unIO  #45 (line in Coconut source)
from prelude.base.types import Left  #46 (line in Coconut source)
from prelude.base.types import Right  #46 (line in Coconut source)
from prelude.base.types import Maybe  #46 (line in Coconut source)
from prelude.base.types import Just  #46 (line in Coconut source)
from prelude.base.types import Nothing  #46 (line in Coconut source)
from prelude.base.types import nothing  #46 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #47 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #48 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  #48 (line in Coconut source)
from prelude.Control.Monad.STM import _catch as _catch_stm  #48 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _layer  #49 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _restored  #49 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _result  #49 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_catch  #49 (line in Coconut source)
import prelude.Control.Exception as _E  #50 (line in Coconut source)
from prelude.Control.Exception import SomeException  # NOQA (re-exported)  #51 (line in Coconut source)
from prelude.Control.Exception import IOError  # NOQA (re-exported)  #51 (line in Coconut source)
from prelude.Control.Exception import Handler  # NOQA (re-exported)  #51 (line in Coconut source)
from prelude.Control.Exception import toException  # NOQA (re-exported)  #51 (line in Coconut source)
from prelude.Control.Exception import fromException  # NOQA (re-exported)  #51 (line in Coconut source)
from prelude.Control.Exception import displayException  # NOQA (re-exported)  #51 (line in Coconut source)
from prelude.Control.Exception import _attempt  # NOQA (re-exported)  #51 (line in Coconut source)
from prelude.Control.Exception import _handled_type  # NOQA (re-exported)  #51 (line in Coconut source)


# The classes:


class MonadThrow(T.Protocol):  #66 (line in Coconut source)
    """
    class Monad m => MonadThrow m where
        throwM :: Exception e => e -> m a
    """  #70 (line in Coconut source)
    @staticmethod  #71 (line in Coconut source)
    def __throwM__(exc: BaseException, /) -> T.Any:  #72 (line in Coconut source)
        ...  #72 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #72 (line in Coconut source)

class MonadCatch(MonadThrow, T.Protocol):  #75 (line in Coconut source)
    """
    class MonadThrow m => MonadCatch m where
        catch :: Exception e => m a -> (e -> m a) -> m a
    """  #79 (line in Coconut source)
    def __catch__(self, handler: _coconut.typing.Callable[[BaseException], T.Any], /) -> T.Any:  #80 (line in Coconut source)
        ...  #80 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #80 (line in Coconut source)

class MonadMask(MonadCatch, T.Protocol):  #83 (line in Coconut source)
    """
    class MonadCatch m => MonadMask m where
        mask :: ((forall a. m a -> m a) -> m b) -> m b
        uninterruptibleMask :: ((forall a. m a -> m a) -> m b) -> m b
        generalBracket :: m a -> (a -> ExitCase b -> m c) -> (a -> m b) -> m (b, c)
    """  #89 (line in Coconut source)
    @staticmethod  #90 (line in Coconut source)
    def __mask__(body: T.Any, /) -> T.Any:  #91 (line in Coconut source)
        ...  #91 (line in Coconut source)


    @staticmethod  #93 (line in Coconut source)
    def __uninterruptibleMask__(body: T.Any, /) -> T.Any:  #94 (line in Coconut source)
        ...  #94 (line in Coconut source)


    def __generalBracket__(self, release: T.Any, use: T.Any, /) -> T.Any:  #96 (line in Coconut source)
        ...  #96 (line in Coconut source)


# Throwing:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #96 (line in Coconut source)

if TYPE_CHECKING:  #102 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    def _throw_at(exc: BaseException, example: T.Any) -> T.Any:  #102 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    @_coconut_match_params('0 exc, example', {"exc": 'BaseException', "example": 'T.Any', "return": 'T.Any'})  #103 (line in Coconut source)
    def _throw_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #102 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #102 (line in Coconut source)

        if TYPE_CHECKING:  #102 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #102 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #102 (line in Coconut source)
        if not _coconut_match_check_0:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #104 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #104 (line in Coconut source)
                exc = _coconut_sentinel  #104 (line in Coconut source)
                example = _coconut_sentinel  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #104 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #104 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_0  #104 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_1  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #104 (line in Coconut source)
                example = _coconut_match_set_name_example  #104 (line in Coconut source)
                if (defines)(example, "__throwM__"):  #104 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__throwM__"))(exc)  #104 (line in Coconut source)
                else:  #104 (line in Coconut source)
                    _coconut_match_check_0 = False  #104 (line in Coconut source)

        if not _coconut_match_check_0:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #105 (line in Coconut source)
            if TYPE_CHECKING:  #105 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #105 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #105 (line in Coconut source)
                exc = _coconut_sentinel  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("exc" not in _coconut_match_kwargs):  #105 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_args[0]  #105 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], IO):  #105 (line in Coconut source)
                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                        _coconut_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #105 (line in Coconut source)

                return _coconut_tail_call_of(_E.throwIO)(exc)  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #106 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #106 (line in Coconut source)
                exc = _coconut_sentinel  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("exc" not in _coconut_match_kwargs):  #106 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_args[0]  #106 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], STM):  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #106 (line in Coconut source)

                return _coconut_tail_call_of(throwSTM)(exc)  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #107 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #107 (line in Coconut source)
                exc = _coconut_sentinel  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("exc" not in _coconut_match_kwargs):  #107 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_args[0]  #107 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], (Left, Right)):  #107 (line in Coconut source)
                    if not _coconut_match_kwargs:  #107 (line in Coconut source)
                        _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #107 (line in Coconut source)

                return _coconut_tail_call_of(Left)(exc)  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #108 (line in Coconut source)
            if _coconut_match_args_len == 2:  #108 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], (Just, Nothing)):  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)

                return nothing  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #109 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #109 (line in Coconut source)
                exc = _coconut_sentinel  #109 (line in Coconut source)
                example = _coconut_sentinel  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #109 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #109 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_2  #109 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_3):  #109 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #109 (line in Coconut source)
                example = _coconut_match_set_name_example  #109 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(error=exc)  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #110 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #110 (line in Coconut source)
                exc = _coconut_sentinel  #110 (line in Coconut source)
                example = _coconut_sentinel  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #110 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #110 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_4  #110 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_5  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #110 (line in Coconut source)
                example = _coconut_match_set_name_example  #110 (line in Coconut source)
                if (defines)(example, "__lift__"):  #110 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(throwM(exc))  #110 (line in Coconut source)
                else:  #110 (line in Coconut source)
                    _coconut_match_check_0 = False  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #111 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #111 (line in Coconut source)
                example = _coconut_sentinel  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #111 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_6  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                example = _coconut_match_set_name_example  #111 (line in Coconut source)
                if (isinstance)(example, list) or _is_plain_tuple(example):  #111 (line in Coconut source)

                    return _coconut_tail_call_of(type(example))()  #111 (line in Coconut source)
                else:  #111 (line in Coconut source)
                    _coconut_match_check_0 = False  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #112 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #112 (line in Coconut source)
                example = _coconut_sentinel  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #112 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_7  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                example = _coconut_match_set_name_example  #112 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadThrow", example)  #112 (line in Coconut source)



        if _coconut_match_check_0 is False:  #102 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _throw_at:', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)




class ThrowM(_coconut.collections.namedtuple("ThrowM", ('exc',)), Polymorphic):  #115 (line in Coconut source)
    """throwM(exc) before it knows what MonadThrow it's in."""  #116 (line in Coconut source)

    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('exc',)  #115 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #115 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #115 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exc,) = _coconut.data_field_getters(1)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)

    @_coconut_tco  #118 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #118 (line in Coconut source)
        return _coconut_tail_call_of(_throw_at)(self.exc, example)  #118 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #120 (line in Coconut source)
        return self  #120 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #122 (line in Coconut source)
        return self  #122 (line in Coconut source)


    def __repr__(self) -> str:  #124 (line in Coconut source)
        return f"throwM({self.exc!r})"  #124 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exc',))  #124 (line in Coconut source)

def throwM(exc: BaseException) -> T.Any:  #127 (line in Coconut source)
    """
    throwM :: (MonadThrow m, Exception e) => e -> m a
    """  #130 (line in Coconut source)
    return ThrowM(exc)  #131 (line in Coconut source)


# Catching:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwM)  #127 (line in Coconut source)


if TYPE_CHECKING:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    def _catch_all(m: T.Any, handler: _coconut.typing.Callable[[BaseException], T.Any]) -> T.Any:  #137 (line in Coconut source)
        """Runs handler on any BaseException that m throws."""  #137 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #137 (line in Coconut source)
else:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    @_coconut_match_params('0 m, handler', {"m": 'T.Any', "handler": '_coconut.typing.Callable[[BaseException], T.Any]', "return": 'T.Any'})  #138 (line in Coconut source)
    def _catch_all(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #137 (line in Coconut source)
        """Runs handler on any BaseException that m throws."""  #137 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #137 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #137 (line in Coconut source)

        if TYPE_CHECKING:  #137 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #137 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #137 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #137 (line in Coconut source)
        if not _coconut_match_check_1:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #140 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #140 (line in Coconut source)
                exc = _coconut_sentinel  #140 (line in Coconut source)
                handler = _coconut_sentinel  #140 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #140 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ThrowM):  #140 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_8, ThrowM, 'ThrowM', 1)  #140 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_9  #140 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #140 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_10[0]  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_1 = True  #140 (line in Coconut source)
            if _coconut_match_check_1:  #140 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #140 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #140 (line in Coconut source)

                return _coconut_tail_call_of(handler)(exc)  #140 (line in Coconut source)

        if not _coconut_match_check_1:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #141 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #141 (line in Coconut source)
                m = _coconut_sentinel  #141 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #141 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _Pure):  #141 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #141 (line in Coconut source)
                    if not _coconut_match_kwargs:  #141 (line in Coconut source)
                        _coconut_match_check_1 = True  #141 (line in Coconut source)
            if _coconut_match_check_1:  #141 (line in Coconut source)
                m = _coconut_match_set_name_m  #141 (line in Coconut source)

                return m  #141 (line in Coconut source)

        if not _coconut_match_check_1:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
            if TYPE_CHECKING:  #142 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #142 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #142 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #142 (line in Coconut source)
                m = _coconut_sentinel  #142 (line in Coconut source)
                handler = _coconut_sentinel  #142 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #142 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #142 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, Polymorphic):  #142 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_11  #142 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_12  #142 (line in Coconut source)
                    if not _coconut_match_kwargs:  #142 (line in Coconut source)
                        _coconut_match_check_1 = True  #142 (line in Coconut source)
            if _coconut_match_check_1:  #142 (line in Coconut source)
                m = _coconut_match_set_name_m  #142 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #142 (line in Coconut source)

                return _coconut_tail_call_of(Deferred)(m, _coconut_complex_partial(_catch_all, {1: handler}, 2, ()))  #142 (line in Coconut source)

        if not _coconut_match_check_1:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #143 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #143 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #143 (line in Coconut source)
                m = _coconut_sentinel  #143 (line in Coconut source)
                handler = _coconut_sentinel  #143 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #143 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #143 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_13  #143 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_14  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_1 = True  #143 (line in Coconut source)
            if _coconut_match_check_1:  #143 (line in Coconut source)
                m = _coconut_match_set_name_m  #143 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #143 (line in Coconut source)
                if (defines)(m, "__catch__"):  #143 (line in Coconut source)

                    return _coconut_tail_call_of(method(m, "__catch__"))(handler)  #143 (line in Coconut source)
                else:  #143 (line in Coconut source)
                    _coconut_match_check_1 = False  #143 (line in Coconut source)

        if not _coconut_match_check_1:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #144 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #144 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #144 (line in Coconut source)
                m = _coconut_sentinel  #144 (line in Coconut source)
                handler = _coconut_sentinel  #144 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #144 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #144 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, IO):  #144 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_15  #144 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_16  #144 (line in Coconut source)
                    if not _coconut_match_kwargs:  #144 (line in Coconut source)
                        _coconut_match_check_1 = True  #144 (line in Coconut source)
            if _coconut_match_check_1:  #144 (line in Coconut source)
                m = _coconut_match_set_name_m  #144 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #144 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: _attempt(m).handle(BaseException, _coconut_base_compose(handler, (asIO, 0, False), (unIO, 0, False))).unwrap())  #144 (line in Coconut source)

        if not _coconut_match_check_1:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #145 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #145 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #145 (line in Coconut source)
                m = _coconut_sentinel  #145 (line in Coconut source)
                handler = _coconut_sentinel  #145 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #145 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #145 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_17, STM):  #145 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_17  #145 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_18  #145 (line in Coconut source)
                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                        _coconut_match_check_1 = True  #145 (line in Coconut source)
            if _coconut_match_check_1:  #145 (line in Coconut source)
                m = _coconut_match_set_name_m  #145 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #145 (line in Coconut source)

                return _coconut_tail_call_of(STM)(_coconut_partial(_catch_stm, BaseException, m, handler))  #145 (line in Coconut source)

        if not _coconut_match_check_1:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #146 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #146 (line in Coconut source)
                m = _coconut_sentinel  #146 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #146 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Right):  #146 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #146 (line in Coconut source)
                    if not _coconut_match_kwargs:  #146 (line in Coconut source)
                        _coconut_match_check_1 = True  #146 (line in Coconut source)
            if _coconut_match_check_1:  #146 (line in Coconut source)
                m = _coconut_match_set_name_m  #146 (line in Coconut source)

                return m  #146 (line in Coconut source)

        if not _coconut_match_check_1:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #147 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #147 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #147 (line in Coconut source)
                exc = _coconut_sentinel  #147 (line in Coconut source)
                handler = _coconut_sentinel  #147 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #147 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #147 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Left):  #147 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, Left, 'Left', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_20  #147 (line in Coconut source)
                    if (_coconut_match_temp_21 is not None) and ((isinstance)(_coconut_match_temp_21[0], BaseException)):  #147 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_21[0]  #147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #147 (line in Coconut source)
                            _coconut_match_check_1 = True  #147 (line in Coconut source)
            if _coconut_match_check_1:  #147 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #147 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #147 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(handler(exc), Left(exc))  #147 (line in Coconut source)

        if not _coconut_match_check_1:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #148 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #148 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #148 (line in Coconut source)
                m = _coconut_sentinel  #148 (line in Coconut source)
                handler = _coconut_sentinel  #148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #148 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #148 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_22  #148 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_23  #148 (line in Coconut source)
                if not _coconut_match_kwargs:  #148 (line in Coconut source)
                    _coconut_match_check_1 = True  #148 (line in Coconut source)
            if _coconut_match_check_1:  #148 (line in Coconut source)
                m = _coconut_match_set_name_m  #148 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #148 (line in Coconut source)
                if (defines)(m, "__controlT__"):  #148 (line in Coconut source)

                    return _coconut_tail_call_of(_lift_catch)(m, _catch_all, m, handler)  #148 (line in Coconut source)
                else:  #148 (line in Coconut source)
                    _coconut_match_check_1 = False  #148 (line in Coconut source)

        if not _coconut_match_check_1:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #149 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #149 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #149 (line in Coconut source)
                m = _coconut_sentinel  #149 (line in Coconut source)
                handler = _coconut_sentinel  #149 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #149 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #149 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_24, Generalizable):  #149 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_24  #149 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_25  #149 (line in Coconut source)
                    if not _coconut_match_kwargs:  #149 (line in Coconut source)
                        _coconut_match_check_1 = True  #149 (line in Coconut source)
            if _coconut_match_check_1:  #149 (line in Coconut source)
                m = _coconut_match_set_name_m  #149 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #149 (line in Coconut source)

                return _coconut_tail_call_of(_catch_all)(m.generalize(), handler)  #149 (line in Coconut source)

        if not _coconut_match_check_1:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #150 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #150 (line in Coconut source)
                m = _coconut_sentinel  #150 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #150 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_1 = True  #150 (line in Coconut source)
            if _coconut_match_check_1:  #150 (line in Coconut source)
                m = _coconut_match_set_name_m  #150 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadCatch", m)  #150 (line in Coconut source)



        if _coconut_match_check_1 is False:  #137 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _catch_all:', _coconut_match_args, _coconut_match_kwargs)  #137 (line in Coconut source)




@_coconut_tco  #153 (line in Coconut source)
def _catch_type(exc_type: T.Any, m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #153 (line in Coconut source)
    return _coconut_tail_call_of(_catch_all)(m, lambda exc: handler(exc) if (isinstance)(exc, exc_type) else throwM(exc))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch_type)  #153 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def catch(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #157 (line in Coconut source)
    """
    catch :: (MonadCatch m, Exception e) => m a -> (e -> m a) -> m a
    -- catches the exception type that handler's parameter is annotated with
    --  (any Exception if it isn't)
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(_handled_type(handler), m, handler)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catch)  #157 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def handle(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #166 (line in Coconut source)
    """
    handle :: (MonadCatch m, Exception e) => (e -> m a) -> m a -> m a
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(catch)(m, handler)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def catchAll(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #173 (line in Coconut source)
    """
    catchAll :: MonadCatch m => m a -> (SomeException -> m a) -> m a
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(SomeException, m, handler)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchAll)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def handleAll(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #180 (line in Coconut source)
    """
    handleAll :: MonadCatch m => (SomeException -> m a) -> m a -> m a
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(catchAll)(m, handler)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleAll)  #180 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def catchIOError(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #187 (line in Coconut source)
    """
    catchIOError :: MonadCatch m => m a -> (IOError -> m a) -> m a
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(OSError, m, handler)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchIOError)  #187 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def handleIOError(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #194 (line in Coconut source)
    """
    handleIOError :: MonadCatch m => (IOError -> m a) -> m a -> m a
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(catchIOError)(m, handler)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleIOError)  #194 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def catchJust(pred: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #201 (line in Coconut source)
    """
    catchJust :: (MonadCatch m, Exception e) => (e -> Maybe b) -> m a -> (b -> m a) -> m a
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(_handled_type(pred), m, lambda exc: _handle_just(pred(exc), handler, exc))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchJust)  #201 (line in Coconut source)


if TYPE_CHECKING:  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    def _handle_just(selected: Maybe[T.Any], handler: _coconut.typing.Callable[[T.Any], T.Any], exc: BaseException) -> T.Any:  #208 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #208 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(selected: Maybe[T.Any], handler: _coconut.typing.Callable[[T.Any], T.Any], exc: BaseException) -> None:  #208 (line in Coconut source)
        if _coconut.isinstance(selected, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(selected, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #208 (line in Coconut source)
            pass  #208 (line in Coconut source)
        else:  #208 (line in Coconut source)
            _coconut.match_must_be_total(selected)  #208 (line in Coconut source)

else:  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    @_coconut_match_params('1 selected, handler, exc', {"selected": 'Maybe[T.Any]', "handler": '_coconut.typing.Callable[[T.Any], T.Any]', "exc": 'BaseException', "return": 'T.Any'})  #209 (line in Coconut source)
    def _handle_just(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #208 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #208 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #208 (line in Coconut source)

        if TYPE_CHECKING:  #208 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #208 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #208 (line in Coconut source)
        if not _coconut_match_check_2:  #210 (line in Coconut source)
            if TYPE_CHECKING:  #210 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #210 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #210 (line in Coconut source)
                b = _coconut_sentinel  #210 (line in Coconut source)
                handler = _coconut_sentinel  #210 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("handler" not in _coconut_match_kwargs):  #210 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #210 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_args[1]  #210 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Just):  #210 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Just, 'Just', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #210 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_27[0]  #210 (line in Coconut source)
                        if not _coconut_match_kwargs:  #210 (line in Coconut source)
                            _coconut_match_check_2 = True  #210 (line in Coconut source)
            if _coconut_match_check_2:  #210 (line in Coconut source)
                b = _coconut_match_set_name_b  #210 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #210 (line in Coconut source)

                return _coconut_tail_call_of(handler)(b)  #210 (line in Coconut source)

        if not _coconut_match_check_2:  #211 (line in Coconut source)
            if TYPE_CHECKING:  #211 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #211 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #211 (line in Coconut source)
                exc = _coconut_sentinel  #211 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("exc" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #211 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("exc")  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Nothing):  #211 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #211 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_29  #211 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_2 = True  #211 (line in Coconut source)
            if _coconut_match_check_2:  #211 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #211 (line in Coconut source)

                return _coconut_tail_call_of(throwM)(exc)  #211 (line in Coconut source)



        if _coconut_match_check_2 is False:  #208 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _handle_just:', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)




@_coconut_tco  #214 (line in Coconut source)
def handleJust(pred: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #214 (line in Coconut source)
    """
    handleJust :: (MonadCatch m, Exception e) => (e -> Maybe b) -> (b -> m a) -> m a -> m a
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(pred, m, handler)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleJust)  #214 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def catchIf(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #221 (line in Coconut source)
    """
    catchIf :: (MonadCatch m, Exception e) => (e -> Bool) -> m a -> (e -> m a) -> m a
    -- e.g. catchIf(isDoesNotExistError, readFile(path), const(pure("")))
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(_handled_type(handler), m, lambda exc: handler(exc) if pred(exc) else throwM(exc))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchIf)  #221 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def handleIf(pred: _coconut.typing.Callable[[T.Any], bool], handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #229 (line in Coconut source)
    """
    handleIf :: (MonadCatch m, Exception e) => (e -> Bool) -> (e -> m a) -> m a -> m a
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(catchIf)(pred, m, handler)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleIf)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def try_(m: T.Any, exc_type: T.Any=Exception) -> T.Any:  #236 (line in Coconut source)
    """
    try :: (MonadCatch m, Exception e) => m a -> m (Either e a)
    -- catches exceptions of type exc_type (by default, any Exception)
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(exc_type, fmap(Right, m), _coconut_base_compose(Left, (pure, 0, False)))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #236 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def tryJust(pred: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], m: T.Any) -> T.Any:  #244 (line in Coconut source)
    """
    tryJust :: (MonadCatch m, Exception e) => (e -> Maybe b) -> m a -> m (Either b a)
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(pred, fmap(Right, m), _coconut_base_compose(Left, (pure, 0, False)))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryJust)  #244 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def catches(m: T.Any, handlers: _coconut.typing.Iterable[Handler[T.Any]]) -> T.Any:  #251 (line in Coconut source)
    """
    catches :: MonadCatch m => m a -> [Handler m a] -> m a
    -- handles an exception with the first handler that catches its type
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(_catch_all)(m, _coconut_partial(_first_handler, tuple(handlers)))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catches)  #251 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def _first_handler(handlers: T.Tuple[Handler[T.Any], ...], exc: BaseException) -> T.Any:  #259 (line in Coconut source)
    return _coconut_tail_call_of(next((h.handler for h in handlers if (isinstance)(exc, _handled_type(h.handler))), throwM))(exc)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_handler)  #259 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def onException(m: T.Any, handler: T.Any) -> T.Any:  #263 (line in Coconut source)
    """
    onException :: MonadCatch m => m a -> m b -> m a
    -- runs handler and rethrows if m throws an exception (but not if it
    --  fails in some other way: see onError)
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(_catch_all)(m, lambda exc: (seqM)(handler, throwM(exc)))  #269 (line in Coconut source)


# Masking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onException)  #263 (line in Coconut source)


if TYPE_CHECKING:  #275 (line in Coconut source)
    @_coconut_tco  #275 (line in Coconut source)
    def _mask_at(name: str, body: T.Any, example: T.Any) -> T.Any:  #275 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #275 (line in Coconut source)
else:  #275 (line in Coconut source)
    @_coconut_tco  #275 (line in Coconut source)
    @_coconut_match_params('0 name, body, example', {"name": 'str', "body": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #276 (line in Coconut source)
    def _mask_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #275 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #275 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #275 (line in Coconut source)

        if TYPE_CHECKING:  #275 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #275 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #275 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #275 (line in Coconut source)
        if not _coconut_match_check_3:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #277 (line in Coconut source)
            if TYPE_CHECKING:  #277 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #277 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #277 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #277 (line in Coconut source)
                name = _coconut_sentinel  #277 (line in Coconut source)
                body = _coconut_sentinel  #277 (line in Coconut source)
                example = _coconut_sentinel  #277 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("body" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #277 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("body")  #277 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #277 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_31  #277 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_temp_32  #277 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_33  #277 (line in Coconut source)
                if not _coconut_match_kwargs:  #277 (line in Coconut source)
                    _coconut_match_check_3 = True  #277 (line in Coconut source)
            if _coconut_match_check_3:  #277 (line in Coconut source)
                name = _coconut_match_set_name_name  #277 (line in Coconut source)
                body = _coconut_match_set_name_body  #277 (line in Coconut source)
                example = _coconut_match_set_name_example  #277 (line in Coconut source)
                if (defines)(example, f"__{name}__"):  #277 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, f"__{name}__"))(body)  #277 (line in Coconut source)
                else:  #277 (line in Coconut source)
                    _coconut_match_check_3 = False  #277 (line in Coconut source)

        if not _coconut_match_check_3:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #278 (line in Coconut source)
            if TYPE_CHECKING:  #278 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #278 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #278 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #278 (line in Coconut source)
                name = _coconut_sentinel  #278 (line in Coconut source)
                body = _coconut_sentinel  #278 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("name" not in _coconut_match_kwargs) and ("body" not in _coconut_match_kwargs):  #278 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #278 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_args[1]  #278 (line in Coconut source)
                if (isinstance)(_coconut_match_args[2], IO):  #278 (line in Coconut source)
                    if not _coconut_match_kwargs:  #278 (line in Coconut source)
                        _coconut_match_check_3 = True  #278 (line in Coconut source)
            if _coconut_match_check_3:  #278 (line in Coconut source)
                name = _coconut_match_set_name_name  #278 (line in Coconut source)
                body = _coconut_match_set_name_body  #278 (line in Coconut source)

                return _coconut_tail_call_of(getattr(_E, name))(lambda restore: asIO(body(_coconut_base_compose(asIO, (restore, 0, False)))))  #278 (line in Coconut source)

        if not _coconut_match_check_3:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #279 (line in Coconut source)
            if TYPE_CHECKING:  #279 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #279 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #279 (line in Coconut source)
                body = _coconut_sentinel  #279 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("body" not in _coconut_match_kwargs):  #279 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_args[1]  #279 (line in Coconut source)
                if (isinstance)(_coconut_match_args[2], (STM, Left, Right)):  #279 (line in Coconut source)
                    if not _coconut_match_kwargs:  #279 (line in Coconut source)
                        _coconut_match_check_3 = True  #279 (line in Coconut source)
            if _coconut_match_check_3:  #279 (line in Coconut source)
                body = _coconut_match_set_name_body  #279 (line in Coconut source)

                return _coconut_tail_call_of(body)(ident)  #279 (line in Coconut source)

        if not _coconut_match_check_3:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #280 (line in Coconut source)
            if TYPE_CHECKING:  #280 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #280 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #280 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #280 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #280 (line in Coconut source)
                name = _coconut_sentinel  #280 (line in Coconut source)
                body = _coconut_sentinel  #280 (line in Coconut source)
                example = _coconut_sentinel  #280 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("body" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #280 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("body")  #280 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #280 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_34  #280 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_temp_35  #280 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_36  #280 (line in Coconut source)
                if not _coconut_match_kwargs:  #280 (line in Coconut source)
                    _coconut_match_check_3 = True  #280 (line in Coconut source)
            if _coconut_match_check_3:  #280 (line in Coconut source)
                name = _coconut_match_set_name_name  #280 (line in Coconut source)
                body = _coconut_match_set_name_body  #280 (line in Coconut source)
                example = _coconut_match_set_name_example  #280 (line in Coconut source)
                if (defines)(example, "__controlT__"):  #280 (line in Coconut source)

                    return _coconut_tail_call_of(_layer)(example, lambda run: ByType(name, _coconut_lambda_partial(_mask_at, name, lambda restore:  #281 (line in Coconut source)
                        run(body(lambda m: _layer(example, lambda run_there: restore(run_there(m))))))))  #282 (line in Coconut source)
                else:  #280 (line in Coconut source)
                    _coconut_match_check_3 = False  #280 (line in Coconut source)

        if not _coconut_match_check_3:  #284 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #284 (line in Coconut source)
            if TYPE_CHECKING:  #284 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #284 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #284 (line in Coconut source)
                example = _coconut_sentinel  #284 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #284 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_37  #284 (line in Coconut source)
                if not _coconut_match_kwargs:  #284 (line in Coconut source)
                    _coconut_match_check_3 = True  #284 (line in Coconut source)
            if _coconut_match_check_3:  #284 (line in Coconut source)
                example = _coconut_match_set_name_example  #284 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadMask", example)  #284 (line in Coconut source)



        if _coconut_match_check_3 is False:  #275 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mask_at:', _coconut_match_args, _coconut_match_kwargs)  #275 (line in Coconut source)




@_coconut_tco  #287 (line in Coconut source)
def mask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> T.Any:  #287 (line in Coconut source)
    """
    mask :: MonadMask m => ((forall a. m a -> m a) -> m b) -> m b
    -- runs body with asynchronous exceptions deferred; body gets a restore
    --  function that runs an action with the masking state from outside
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("mask", _coconut_partial(_mask_at, "mask", body))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask)  #287 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def mask_(m: T.Any) -> T.Any:  #296 (line in Coconut source)
    """
    mask_ :: MonadMask m => m a -> m a
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda _: m)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask_)  #296 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def uninterruptibleMask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> T.Any:  #303 (line in Coconut source)
    """
    uninterruptibleMask :: MonadMask m => ((forall a. m a -> m a) -> m b) -> m b
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("uninterruptibleMask", _coconut_partial(_mask_at, "uninterruptibleMask", body))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask)  #303 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def uninterruptibleMask_(m: T.Any) -> T.Any:  #310 (line in Coconut source)
    """
    uninterruptibleMask_ :: MonadMask m => m a -> m a
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(uninterruptibleMask)(lambda _: m)  #314 (line in Coconut source)


# Brackets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask_)  #310 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #320 (line in Coconut source)
class _coconut_union_ExitCase(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #320 (line in Coconut source)
    """
    data ExitCase a = ExitCaseSuccess a | ExitCaseException SomeException | ExitCaseAbort
    -- how the use of a resource ended: ExitCaseAbort is for failures that
    --  aren't exceptions, such as throwE in an ExceptT
    """  #325 (line in Coconut source)
    __slots__ = ()  #320 (line in Coconut source)
    if TYPE_CHECKING:  #320 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ExitCase[_coconut.typing.Any]], ...]]'  #320 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExitCase[_coconut.typing.Any]]]'  #320 (line in Coconut source)
    else:  #320 (line in Coconut source)
        _coconut_union_variants = ('ExitCaseSuccess', 'ExitCaseException', 'ExitCaseAbort')  #320 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ExitCase'))(_coconut_union_ExitCase)  #320 (line in Coconut source)
if TYPE_CHECKING:  #326 (line in Coconut source)
    class _coconut_data_fields_ExitCaseSuccess(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #326 (line in Coconut source)
        __match_args__ = ('x',)  #326 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #326 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #326 (line in Coconut source)
        @_coconut.property  #326 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #326 (line in Coconut source)
            raise _coconut.NotImplementedError()  #326 (line in Coconut source)
else:  #326 (line in Coconut source)
    class _coconut_data_fields_ExitCaseSuccess(_coconut.typing.NamedTuple("ExitCaseSuccess", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #326 (line in Coconut source)
        __slots__ = ()  #326 (line in Coconut source)
class ExitCaseSuccess(_coconut_union_ExitCase[_coconut_typevar_A_0], _coconut_data_fields_ExitCaseSuccess[_coconut_typevar_A_0], _coconut.union_variant):  #326 (line in Coconut source)
    __slots__ = ()  #326 (line in Coconut source)
    _coconut_is_data = True  #326 (line in Coconut source)
    __match_args__ = ('x',)  #326 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #326 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #326 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #326 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #326 (line in Coconut source)
    def __eq__(self, other):  #326 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #326 (line in Coconut source)
    def __hash__(self):  #326 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #326 (line in Coconut source)
    if not TYPE_CHECKING:  #326 (line in Coconut source)
        x: _coconut_typevar_A_0  #326 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #326 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #326 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #326 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #326 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #326 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #326 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #326 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #326 (line in Coconut source)
if TYPE_CHECKING:  #327 (line in Coconut source)
    class _coconut_data_fields_ExitCaseException(_coconut.typing.Tuple['BaseException'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #327 (line in Coconut source)
        __match_args__ = ('exc',)  #327 (line in Coconut source)
        def __new__(cls, exc: 'BaseException') -> 'ExitCaseException[_coconut.typing.Any]':  #327 (line in Coconut source)
            raise _coconut.NotImplementedError()  #327 (line in Coconut source)
        @_coconut.property  #327 (line in Coconut source)
        def exc(self) -> 'BaseException':  #327 (line in Coconut source)
            raise _coconut.NotImplementedError()  #327 (line in Coconut source)
else:  #327 (line in Coconut source)
    class _coconut_data_fields_ExitCaseException(_coconut.typing.NamedTuple("ExitCaseException", [("exc", 'BaseException')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #327 (line in Coconut source)
        __slots__ = ()  #327 (line in Coconut source)
class ExitCaseException(_coconut_union_ExitCase[_coconut_typevar_A_0], _coconut_data_fields_ExitCaseException[_coconut_typevar_A_0], _coconut.union_variant):  #327 (line in Coconut source)
    __slots__ = ()  #327 (line in Coconut source)
    _coconut_is_data = True  #327 (line in Coconut source)
    __match_args__ = ('exc',)  #327 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #327 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #327 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #327 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #327 (line in Coconut source)
    def __eq__(self, other):  #327 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #327 (line in Coconut source)
    def __hash__(self):  #327 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #327 (line in Coconut source)
    if not TYPE_CHECKING:  #327 (line in Coconut source)
        exc: BaseException  #327 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #327 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #327 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #327 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #327 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #327 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exc,) = _coconut.data_field_getters(1)  #327 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #327 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exc',))  #327 (line in Coconut source)
class ExitCaseAbort(_coconut_union_ExitCase[_coconut_typevar_A_0], _coconut.collections.namedtuple("ExitCaseAbort", ()), _coconut.union_variant):  #328 (line in Coconut source)
    __slots__ = ()  #328 (line in Coconut source)
    _coconut_is_data = True  #328 (line in Coconut source)
    __match_args__ = ()  #328 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #328 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #328 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #328 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #328 (line in Coconut source)
    def __eq__(self, other):  #328 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #328 (line in Coconut source)
    def __hash__(self):  #328 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #328 (line in Coconut source)
    if not TYPE_CHECKING:  #328 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #328 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #328 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #328 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #328 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #328 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #328 (line in Coconut source)



if TYPE_CHECKING:  #320 (line in Coconut source)
    ExitCase = _coconut.typing.Union[ExitCaseSuccess[_coconut_typevar_A_0], ExitCaseException[_coconut_typevar_A_0], ExitCaseAbort[_coconut_typevar_A_0]]  #320 (line in Coconut source)
else:  #320 (line in Coconut source)
    _coconut_union_ExitCase.__union_variants__ = (ExitCaseSuccess, ExitCaseException, ExitCaseAbort)  #320 (line in Coconut source)
    _coconut_union_ExitCase.__union__ = _coconut_union_ExitCase  #320 (line in Coconut source)
    ExitCase = _coconut_union_ExitCase  #320 (line in Coconut source)

if TYPE_CHECKING:  #331 (line in Coconut source)
    @_coconut_tco  #331 (line in Coconut source)
    def generalBracket(acquire: T.Any, release: _coconut.typing.Callable[[T.Any, ExitCase], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #331 (line in Coconut source)
        """
    generalBracket :: MonadMask m => m a -> (a -> ExitCase b -> m c) -> (a -> m b) -> m (b, c)
    -- acquires a resource, uses it, and then always releases it; release
    --  also gets how the use ended, and its result is returned too
    """  #331 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #331 (line in Coconut source)
else:  #331 (line in Coconut source)
    @_coconut_tco  #331 (line in Coconut source)
    @_coconut_match_params('0 acquire, release, use', {"acquire": 'T.Any', "release": '_coconut.typing.Callable[[T.Any, ExitCase], T.Any]', "use": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #336 (line in Coconut source)
    def generalBracket(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #331 (line in Coconut source)
        """
    generalBracket :: MonadMask m => m a -> (a -> ExitCase b -> m c) -> (a -> m b) -> m (b, c)
    -- acquires a resource, uses it, and then always releases it; release
    --  also gets how the use ended, and its result is returned too
    """  #331 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #331 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #331 (line in Coconut source)
        while True:  #331 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #331 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #331 (line in Coconut source)

            if TYPE_CHECKING:  #331 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #331 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #331 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #331 (line in Coconut source)
            if not _coconut_match_check_4:  #338 (line in Coconut source)
                if TYPE_CHECKING:  #338 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_sentinel  #338 (line in Coconut source)
                    exc = _coconut_sentinel  #338 (line in Coconut source)
                if _coconut_match_args_len == 3:  #338 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #338 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, ThrowM):  #338 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_match_temp_38, ThrowM, 'ThrowM', 1)  #338 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #338 (line in Coconut source)
                            _coconut_match_set_name_exc = _coconut_match_temp_39[0]  #338 (line in Coconut source)
                            if not _coconut_match_kwargs:  #338 (line in Coconut source)
                                _coconut_match_check_4 = True  #338 (line in Coconut source)
                if _coconut_match_check_4:  #338 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #338 (line in Coconut source)

                    return _coconut_tail_call_of(throwM)(exc)  #338 (line in Coconut source)

            if not _coconut_match_check_4:  #339 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #339 (line in Coconut source)
                if TYPE_CHECKING:  #339 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #339 (line in Coconut source)
                    _coconut_match_set_name_acquire = _coconut_sentinel  #339 (line in Coconut source)
                    _coconut_match_set_name_release = _coconut_sentinel  #339 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_sentinel  #339 (line in Coconut source)
                    acquire = _coconut_sentinel  #339 (line in Coconut source)
                    release = _coconut_sentinel  #339 (line in Coconut source)
                    use = _coconut_sentinel  #339 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("acquire" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("use" in _coconut_match_kwargs)):  #339 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acquire")  #339 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("release")  #339 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("use")  #339 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_40, Polymorphic):  #339 (line in Coconut source)
                        _coconut_match_set_name_acquire = _coconut_match_temp_40  #339 (line in Coconut source)
                        _coconut_match_set_name_release = _coconut_match_temp_41  #339 (line in Coconut source)
                        _coconut_match_set_name_use = _coconut_match_temp_42  #339 (line in Coconut source)
                        if not _coconut_match_kwargs:  #339 (line in Coconut source)
                            _coconut_match_check_4 = True  #339 (line in Coconut source)
                if _coconut_match_check_4:  #339 (line in Coconut source)
                    acquire = _coconut_match_set_name_acquire  #339 (line in Coconut source)
                    release = _coconut_match_set_name_release  #339 (line in Coconut source)
                    use = _coconut_match_set_name_use  #339 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(acquire, _coconut_complex_partial(generalBracket, {1: release, 2: use}, 3, ()))  #339 (line in Coconut source)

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
                    _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acquire")  #340 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("release")  #340 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("use")  #340 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_43, Generalizable):  #340 (line in Coconut source)
                        _coconut_match_set_name_acquire = _coconut_match_temp_43  #340 (line in Coconut source)
                        _coconut_match_set_name_release = _coconut_match_temp_44  #340 (line in Coconut source)
                        _coconut_match_set_name_use = _coconut_match_temp_45  #340 (line in Coconut source)
                        if not _coconut_match_kwargs:  #340 (line in Coconut source)
                            _coconut_match_check_4 = True  #340 (line in Coconut source)
                if _coconut_match_check_4:  #340 (line in Coconut source)
                    acquire = _coconut_match_set_name_acquire  #340 (line in Coconut source)
                    release = _coconut_match_set_name_release  #340 (line in Coconut source)
                    use = _coconut_match_set_name_use  #340 (line in Coconut source)

                    try:  #340 (line in Coconut source)
                        _coconut_tre_check_0 = generalBracket is _coconut_recursive_func_0  #340 (line in Coconut source)
                    except _coconut.NameError:  #340 (line in Coconut source)
                        _coconut_tre_check_0 = False  #340 (line in Coconut source)
                    if _coconut_tre_check_0:  #340 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acquire.generalize(), release, use)  #340 (line in Coconut source)
                        continue  #340 (line in Coconut source)
                    else:  #340 (line in Coconut source)
                        return _coconut_tail_call_of(generalBracket)(acquire.generalize(), release, use)  #340 (line in Coconut source)


            if not _coconut_match_check_4:  #341 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #341 (line in Coconut source)
                if TYPE_CHECKING:  #341 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #341 (line in Coconut source)
                    _coconut_match_set_name_acquire = _coconut_sentinel  #341 (line in Coconut source)
                    _coconut_match_set_name_release = _coconut_sentinel  #341 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_sentinel  #341 (line in Coconut source)
                    acquire = _coconut_sentinel  #341 (line in Coconut source)
                    release = _coconut_sentinel  #341 (line in Coconut source)
                    use = _coconut_sentinel  #341 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("acquire" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("use" in _coconut_match_kwargs)):  #341 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acquire")  #341 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("release")  #341 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("use")  #341 (line in Coconut source)
                    _coconut_match_set_name_acquire = _coconut_match_temp_46  #341 (line in Coconut source)
                    _coconut_match_set_name_release = _coconut_match_temp_47  #341 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_match_temp_48  #341 (line in Coconut source)
                    if not _coconut_match_kwargs:  #341 (line in Coconut source)
                        _coconut_match_check_4 = True  #341 (line in Coconut source)
                if _coconut_match_check_4:  #341 (line in Coconut source)
                    acquire = _coconut_match_set_name_acquire  #341 (line in Coconut source)
                    release = _coconut_match_set_name_release  #341 (line in Coconut source)
                    use = _coconut_match_set_name_use  #341 (line in Coconut source)
                    if (defines)(acquire, "__generalBracket__"):  #341 (line in Coconut source)

                        return _coconut_tail_call_of(method(acquire, "__generalBracket__"))(release, use)  #342 (line in Coconut source)
                    else:  #341 (line in Coconut source)
                        _coconut_match_check_4 = False  #341 (line in Coconut source)

            if not _coconut_match_check_4:  #343 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #343 (line in Coconut source)
                if TYPE_CHECKING:  #343 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #343 (line in Coconut source)
                    _coconut_match_set_name_acquire = _coconut_sentinel  #343 (line in Coconut source)
                    _coconut_match_set_name_release = _coconut_sentinel  #343 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_sentinel  #343 (line in Coconut source)
                    acquire = _coconut_sentinel  #343 (line in Coconut source)
                    release = _coconut_sentinel  #343 (line in Coconut source)
                    use = _coconut_sentinel  #343 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("acquire" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("use" in _coconut_match_kwargs)):  #343 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acquire")  #343 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("release")  #343 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("use")  #343 (line in Coconut source)
                    _coconut_match_set_name_acquire = _coconut_match_temp_49  #343 (line in Coconut source)
                    _coconut_match_set_name_release = _coconut_match_temp_50  #343 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_match_temp_51  #343 (line in Coconut source)
                    if not _coconut_match_kwargs:  #343 (line in Coconut source)
                        _coconut_match_check_4 = True  #343 (line in Coconut source)
                if _coconut_match_check_4:  #343 (line in Coconut source)
                    acquire = _coconut_match_set_name_acquire  #343 (line in Coconut source)
                    release = _coconut_match_set_name_release  #343 (line in Coconut source)
                    use = _coconut_match_set_name_use  #343 (line in Coconut source)
                    if (isinstance)(acquire, (IO, STM, Left, Right)) or (defines)(acquire, "__catch__"):  #343 (line in Coconut source)

                        return _coconut_tail_call_of((asTypeOf))(mask(lambda restore: (bind)(acquire, (lambda x:  #344 (line in Coconut source)
                            (bind)(_exited(restore(use(x))), (lambda exited: (bind)(release(x, exited), _coconut_partial(_finish, exited))))))),  #345 (line in Coconut source)
                            acquire)  #346 (line in Coconut source)
                    else:  #343 (line in Coconut source)
                        _coconut_match_check_4 = False  #343 (line in Coconut source)

            if not _coconut_match_check_4:  #347 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #347 (line in Coconut source)
                if TYPE_CHECKING:  #347 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #347 (line in Coconut source)
                    _coconut_match_set_name_acquire = _coconut_sentinel  #347 (line in Coconut source)
                    _coconut_match_set_name_release = _coconut_sentinel  #347 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_sentinel  #347 (line in Coconut source)
                    acquire = _coconut_sentinel  #347 (line in Coconut source)
                    release = _coconut_sentinel  #347 (line in Coconut source)
                    use = _coconut_sentinel  #347 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("acquire" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("use" in _coconut_match_kwargs)):  #347 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acquire")  #347 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("release")  #347 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("use")  #347 (line in Coconut source)
                    _coconut_match_set_name_acquire = _coconut_match_temp_52  #347 (line in Coconut source)
                    _coconut_match_set_name_release = _coconut_match_temp_53  #347 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_match_temp_54  #347 (line in Coconut source)
                    if not _coconut_match_kwargs:  #347 (line in Coconut source)
                        _coconut_match_check_4 = True  #347 (line in Coconut source)
                if _coconut_match_check_4:  #347 (line in Coconut source)
                    acquire = _coconut_match_set_name_acquire  #347 (line in Coconut source)
                    release = _coconut_match_set_name_release  #347 (line in Coconut source)
                    use = _coconut_match_set_name_use  #347 (line in Coconut source)
                    if (defines)(acquire, "__controlT__"):  #347 (line in Coconut source)

                        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #348 (line in Coconut source)
                            if TYPE_CHECKING:  #348 (line in Coconut source)
                                run = _coconut.typing.cast(_coconut.typing.Any, None)  #348 (line in Coconut source)
                            else:  #348 (line in Coconut source)
                                try: run = _coconut_lambda_locals_0['run'] if 'run' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #348 (line in Coconut source)
                                except _coconut.NameError: pass  #348 (line in Coconut source)
                            @_coconut_tco  #348 (line in Coconut source)
                            @_coconut_match_params('1 _coconut_match_arg_0')  #348 (line in Coconut source)
                            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #348 (line in Coconut source)
                                _coconut_match_check_5 = False  #348 (line in Coconut source)
                                if TYPE_CHECKING:  #348 (line in Coconut source)
                                    _coconut_match_set_name_used = _coconut_sentinel  #348 (line in Coconut source)
                                    _coconut_match_set_name_released = _coconut_sentinel  #348 (line in Coconut source)
                                    used = _coconut_sentinel  #348 (line in Coconut source)
                                    released = _coconut_sentinel  #348 (line in Coconut source)
                                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #352 (line in Coconut source)

                                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #348 (line in Coconut source)
                                if _coconut_match_args_len == 1:  #348 (line in Coconut source)
                                    _coconut_match_temp_55 = _coconut_match_args[0]  #348 (line in Coconut source)
                                    if ((_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_55) == 2):  #348 (line in Coconut source)
                                        _coconut_match_set_name_used = _coconut_match_temp_55[0]  #348 (line in Coconut source)
                                        _coconut_match_set_name_released = _coconut_match_temp_55[1]  #348 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #348 (line in Coconut source)
                                            _coconut_match_check_5 = True  #348 (line in Coconut source)
                                if _coconut_match_check_5:  #348 (line in Coconut source)
                                    used = _coconut_match_set_name_used  #348 (line in Coconut source)
                                    released = _coconut_match_set_name_released  #348 (line in Coconut source)
                                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)):  #348 (line in Coconut source)
                                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \') `bind` (def ((used, released)) => run(_finish_layer(acquire, _result(acquire, used), used, released))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #348 (line in Coconut source)
                                if _coconut_match_check_5 is False:  #348 (line in Coconut source)
                                    raise _coconut_FunctionMatchError(') `bind` (def ((used, released)) => run(_finish_layer(acquire, _result(acquire, used), used, released))))', _coconut_match_args, _coconut_match_kwargs)  #348 (line in Coconut source)
                                return _coconut_tail_call_of(run)(_finish_layer(acquire, _result(acquire, used), used, released))  #352 (line in Coconut source)

                            return _coconut_lambda_0  #348 (line in Coconut source)
                        return _coconut_tail_call_of(_layer)(acquire, lambda run:  #348 (line in Coconut source)
                            (bind)(  #352 (line in Coconut source)
                            generalBracket(  #348 (line in Coconut source)
                            run(acquire),  #349 (line in Coconut source)
                            _coconut_partial(_release_layer, acquire, run, release),  #350 (line in Coconut source)
                            lambda acquired: run((bind)(_restored(acquire, acquired), use))), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #351 (line in Coconut source)
                            (lambda: (lambda: run, ))))))  #352 (line in Coconut source)
                    else:  #347 (line in Coconut source)
                        _coconut_match_check_4 = False  #347 (line in Coconut source)

            if not _coconut_match_check_4:  #353 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #353 (line in Coconut source)
                if TYPE_CHECKING:  #353 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #353 (line in Coconut source)
                    _coconut_match_set_name_acquire = _coconut_sentinel  #353 (line in Coconut source)
                    acquire = _coconut_sentinel  #353 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("acquire" not in _coconut_match_kwargs):  #353 (line in Coconut source)
                    _coconut_match_set_name_acquire = _coconut_match_args[0]  #353 (line in Coconut source)
                    if not _coconut_match_kwargs:  #353 (line in Coconut source)
                        _coconut_match_check_4 = True  #353 (line in Coconut source)
                if _coconut_match_check_4:  #353 (line in Coconut source)
                    acquire = _coconut_match_set_name_acquire  #353 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("MonadMask", acquire)  #353 (line in Coconut source)



            if _coconut_match_check_4 is False:  #331 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def generalBracket:', _coconut_match_args, _coconut_match_kwargs)  #331 (line in Coconut source)
            return None  #331 (line in Coconut source)

    _coconut_recursive_func_0 = generalBracket  #331 (line in Coconut source)



@_coconut_tco  #356 (line in Coconut source)
def _exited(m: T.Any) -> T.Any:  #356 (line in Coconut source)
    """Runs m, returning how it ended instead of throwing."""  #357 (line in Coconut source)
    return _coconut_tail_call_of(_catch_all)(fmap(ExitCaseSuccess, m), _coconut_base_compose(ExitCaseException, (pure, 0, False)))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exited)  #356 (line in Coconut source)


if TYPE_CHECKING:  #361 (line in Coconut source)
    @_coconut_tco  #361 (line in Coconut source)
    def _finish(exited: ExitCase, released: T.Any) -> T.Any:  #361 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #361 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(exited: ExitCase, released: T.Any) -> None:  #361 (line in Coconut source)
        if _coconut.isinstance(exited, ExitCaseSuccess) or _coconut.isinstance(exited, ExitCaseException) or _coconut.isinstance(exited, ExitCaseAbort):  #361 (line in Coconut source)
            pass  #361 (line in Coconut source)
        else:  #361 (line in Coconut source)
            _coconut.match_must_be_total(exited)  #361 (line in Coconut source)

else:  #361 (line in Coconut source)
    @_coconut_tco  #361 (line in Coconut source)
    @_coconut_match_params('1 exited, released', {"exited": 'ExitCase', "released": 'T.Any', "return": 'T.Any'})  #362 (line in Coconut source)
    def _finish(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #361 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #361 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #361 (line in Coconut source)

        if TYPE_CHECKING:  #361 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #361 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #361 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #361 (line in Coconut source)
        if not _coconut_match_check_6:  #363 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #363 (line in Coconut source)
            if TYPE_CHECKING:  #363 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #363 (line in Coconut source)
                _coconut_match_set_name_released = _coconut_sentinel  #363 (line in Coconut source)
                x = _coconut_sentinel  #363 (line in Coconut source)
                released = _coconut_sentinel  #363 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("released" in _coconut_match_kwargs)):  #363 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #363 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("released")  #363 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, ExitCaseSuccess):  #363 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is ExitCaseSuccess and _coconut.len(_coconut_match_temp_56) == 1 else _coconut_match_data_fields(_coconut_match_temp_56, ExitCaseSuccess, 'ExitCaseSuccess', 1)  #363 (line in Coconut source)
                    _coconut_match_set_name_released = _coconut_match_temp_57  #363 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #363 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_58[0]  #363 (line in Coconut source)
                        if not _coconut_match_kwargs:  #363 (line in Coconut source)
                            _coconut_match_check_6 = True  #363 (line in Coconut source)
            if _coconut_match_check_6:  #363 (line in Coconut source)
                x = _coconut_match_set_name_x  #363 (line in Coconut source)
                released = _coconut_match_set_name_released  #363 (line in Coconut source)

                return _coconut_tail_call_of(pure)((x, released))  #363 (line in Coconut source)

        if not _coconut_match_check_6:  #364 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #364 (line in Coconut source)
            if TYPE_CHECKING:  #364 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #364 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #364 (line in Coconut source)
                exc = _coconut_sentinel  #364 (line in Coconut source)
            if _coconut_match_args_len == 2:  #364 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #364 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, ExitCaseException):  #364 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is ExitCaseException and _coconut.len(_coconut_match_temp_59) == 1 else _coconut_match_data_fields(_coconut_match_temp_59, ExitCaseException, 'ExitCaseException', 1)  #364 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #364 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_60[0]  #364 (line in Coconut source)
                        if not _coconut_match_kwargs:  #364 (line in Coconut source)
                            _coconut_match_check_6 = True  #364 (line in Coconut source)
            if _coconut_match_check_6:  #364 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #364 (line in Coconut source)

                return _coconut_tail_call_of(throwM)(exc)  #364 (line in Coconut source)

        if not _coconut_match_check_6:  #365 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #365 (line in Coconut source)
            if TYPE_CHECKING:  #365 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #365 (line in Coconut source)
                _coconut_match_set_name_released = _coconut_sentinel  #365 (line in Coconut source)
                released = _coconut_sentinel  #365 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("released" in _coconut_match_kwargs)):  #365 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0]  #365 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("released")  #365 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, ExitCaseAbort):  #365 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is ExitCaseAbort and _coconut.len(_coconut_match_temp_61) == 0 else _coconut_match_data_fields(_coconut_match_temp_61, ExitCaseAbort, 'ExitCaseAbort', 0)  #365 (line in Coconut source)
                    _coconut_match_set_name_released = _coconut_match_temp_62  #365 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #365 (line in Coconut source)
                        if not _coconut_match_kwargs:  #365 (line in Coconut source)
                            _coconut_match_check_6 = True  #365 (line in Coconut source)
            if _coconut_match_check_6:  #365 (line in Coconut source)
                released = _coconut_match_set_name_released  #365 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadMask", released)  #365 (line in Coconut source)


# In a transformer, the inner monad's bracket sees the layer's states (what
#  run returns), where a use that succeeded there could still have failed in
#  this layer. The states thread through acquire, use, and release in turn.



        if _coconut_match_check_6 is False:  #361 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finish:', _coconut_match_args, _coconut_match_kwargs)  #361 (line in Coconut source)




if TYPE_CHECKING:  #373 (line in Coconut source)
    @_coconut_tco  #373 (line in Coconut source)
    def _release_layer(t: T.Any, run: T.Any, release: T.Any, acquired: T.Any, exited: ExitCase) -> T.Any:  #373 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #373 (line in Coconut source)
else:  #373 (line in Coconut source)
    @_coconut_tco  #373 (line in Coconut source)
    @_coconut_match_params('0 t, run, release, acquired, exited', {"t": 'T.Any', "run": 'T.Any', "release": 'T.Any', "acquired": 'T.Any', "exited": 'ExitCase', "return": 'T.Any'})  #374 (line in Coconut source)
    def _release_layer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #373 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #373 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #373 (line in Coconut source)

        if TYPE_CHECKING:  #373 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #373 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #373 (line in Coconut source)
        if not _coconut_match_check_7:  #375 (line in Coconut source)
            if TYPE_CHECKING:  #375 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #375 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_sentinel  #375 (line in Coconut source)
                t = _coconut_sentinel  #375 (line in Coconut source)
                acquired = _coconut_sentinel  #375 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("t" not in _coconut_match_kwargs) and ("acquired" not in _coconut_match_kwargs):  #375 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_args[0]  #375 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_match_args[3]  #375 (line in Coconut source)
                if not _coconut_match_kwargs:  #375 (line in Coconut source)
                    _coconut_match_check_7 = True  #375 (line in Coconut source)
            if _coconut_match_check_7:  #375 (line in Coconut source)
                t = _coconut_match_set_name_t  #375 (line in Coconut source)
                acquired = _coconut_match_set_name_acquired  #375 (line in Coconut source)
                if not _result(t, acquired):  #375 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(acquired)  #375 (line in Coconut source)
                else:  #375 (line in Coconut source)
                    _coconut_match_check_7 = False  #375 (line in Coconut source)

        if not _coconut_match_check_7:  #376 (line in Coconut source)
            if TYPE_CHECKING:  #376 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #376 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #376 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #376 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_sentinel  #376 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_sentinel  #376 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_sentinel  #376 (line in Coconut source)
                t = _coconut_sentinel  #376 (line in Coconut source)
                run = _coconut_sentinel  #376 (line in Coconut source)
                release = _coconut_sentinel  #376 (line in Coconut source)
                acquired = _coconut_sentinel  #376 (line in Coconut source)
                used = _coconut_sentinel  #376 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("t" not in _coconut_match_kwargs) and ("run" not in _coconut_match_kwargs) and ("release" not in _coconut_match_kwargs) and ("acquired" not in _coconut_match_kwargs):  #376 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_args[0]  #376 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[1]  #376 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_match_args[2]  #376 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_match_args[3]  #376 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[4]  #376 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, ExitCaseSuccess):  #376 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is ExitCaseSuccess and _coconut.len(_coconut_match_temp_64) == 1 else _coconut_match_data_fields(_coconut_match_temp_64, ExitCaseSuccess, 'ExitCaseSuccess', 1)  #376 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #376 (line in Coconut source)
                        _coconut_match_set_name_used = _coconut_match_temp_65[0]  #376 (line in Coconut source)
                        if not _coconut_match_kwargs:  #376 (line in Coconut source)
                            _coconut_match_check_7 = True  #376 (line in Coconut source)
            if _coconut_match_check_7:  #376 (line in Coconut source)
                t = _coconut_match_set_name_t  #376 (line in Coconut source)
                run = _coconut_match_set_name_run  #376 (line in Coconut source)
                release = _coconut_match_set_name_release  #376 (line in Coconut source)
                acquired = _coconut_match_set_name_acquired  #376 (line in Coconut source)
                used = _coconut_match_set_name_used  #376 (line in Coconut source)
                if _result(t, used):  #376 (line in Coconut source)

                    return _coconut_tail_call_of(run)((bind)(_restored(t, used), (lambda x: release(_got(t, acquired), ExitCaseSuccess(x)))))  #377 (line in Coconut source)
                else:  #376 (line in Coconut source)
                    _coconut_match_check_7 = False  #376 (line in Coconut source)

        if not _coconut_match_check_7:  #378 (line in Coconut source)
            if TYPE_CHECKING:  #378 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #378 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #378 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #378 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_sentinel  #378 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_sentinel  #378 (line in Coconut source)
                t = _coconut_sentinel  #378 (line in Coconut source)
                run = _coconut_sentinel  #378 (line in Coconut source)
                release = _coconut_sentinel  #378 (line in Coconut source)
                acquired = _coconut_sentinel  #378 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("t" not in _coconut_match_kwargs) and ("run" not in _coconut_match_kwargs) and ("release" not in _coconut_match_kwargs) and ("acquired" not in _coconut_match_kwargs):  #378 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_args[0]  #378 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[1]  #378 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_match_args[2]  #378 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_match_args[3]  #378 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[4]  #378 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, ExitCaseSuccess):  #378 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is ExitCaseSuccess and _coconut.len(_coconut_match_temp_66) == 1 else _coconut_match_data_fields(_coconut_match_temp_66, ExitCaseSuccess, 'ExitCaseSuccess', 1)  #378 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #378 (line in Coconut source)
                        if not _coconut_match_kwargs:  #378 (line in Coconut source)
                            _coconut_match_check_7 = True  #378 (line in Coconut source)
            if _coconut_match_check_7:  #378 (line in Coconut source)
                t = _coconut_match_set_name_t  #378 (line in Coconut source)
                run = _coconut_match_set_name_run  #378 (line in Coconut source)
                release = _coconut_match_set_name_release  #378 (line in Coconut source)
                acquired = _coconut_match_set_name_acquired  #378 (line in Coconut source)

                return _coconut_tail_call_of(run)((bind)(_restored(t, acquired), (lambda x: release(x, ExitCaseAbort()))))  #379 (line in Coconut source)

        if not _coconut_match_check_7:  #380 (line in Coconut source)
            if TYPE_CHECKING:  #380 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #380 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #380 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #380 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_sentinel  #380 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_sentinel  #380 (line in Coconut source)
                _coconut_match_set_name_exited = _coconut_sentinel  #380 (line in Coconut source)
                t = _coconut_sentinel  #380 (line in Coconut source)
                run = _coconut_sentinel  #380 (line in Coconut source)
                release = _coconut_sentinel  #380 (line in Coconut source)
                acquired = _coconut_sentinel  #380 (line in Coconut source)
                exited = _coconut_sentinel  #380 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("release" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("acquired" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("exited" in _coconut_match_kwargs)):  #380 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #380 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("run")  #380 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("release")  #380 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("acquired")  #380 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("exited")  #380 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_68  #380 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_69  #380 (line in Coconut source)
                _coconut_match_set_name_release = _coconut_match_temp_70  #380 (line in Coconut source)
                _coconut_match_set_name_acquired = _coconut_match_temp_71  #380 (line in Coconut source)
                _coconut_match_set_name_exited = _coconut_match_temp_72  #380 (line in Coconut source)
                if not _coconut_match_kwargs:  #380 (line in Coconut source)
                    _coconut_match_check_7 = True  #380 (line in Coconut source)
            if _coconut_match_check_7:  #380 (line in Coconut source)
                t = _coconut_match_set_name_t  #380 (line in Coconut source)
                run = _coconut_match_set_name_run  #380 (line in Coconut source)
                release = _coconut_match_set_name_release  #380 (line in Coconut source)
                acquired = _coconut_match_set_name_acquired  #380 (line in Coconut source)
                exited = _coconut_match_set_name_exited  #380 (line in Coconut source)

                return _coconut_tail_call_of(run)((bind)(_restored(t, acquired), (lambda x: release(x, exited))))  #380 (line in Coconut source)



        if _coconut_match_check_7 is False:  #373 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _release_layer:', _coconut_match_args, _coconut_match_kwargs)  #373 (line in Coconut source)




@_coconut_tco  #383 (line in Coconut source)
def _got(t: T.Any, state: T.Any) -> T.Any:  #383 (line in Coconut source)
    return _coconut_tail_call_of(fromJust)(_result(t, state))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_got)  #383 (line in Coconut source)


if TYPE_CHECKING:  #386 (line in Coconut source)
    @_coconut_tco  #386 (line in Coconut source)
    def _finish_layer(t: T.Any, result: Maybe[T.Any], used: T.Any, released: T.Any) -> T.Any:  #386 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #386 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(t: T.Any, result: Maybe[T.Any], used: T.Any, released: T.Any) -> None:  #386 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(result, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #386 (line in Coconut source)
            pass  #386 (line in Coconut source)
        else:  #386 (line in Coconut source)
            _coconut.match_must_be_total(result)  #386 (line in Coconut source)

else:  #386 (line in Coconut source)
    @_coconut_tco  #386 (line in Coconut source)
    @_coconut_match_params('2 t, result, used, released', {"t": 'T.Any', "result": 'Maybe[T.Any]', "used": 'T.Any', "released": 'T.Any', "return": 'T.Any'})  #387 (line in Coconut source)
    def _finish_layer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #386 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #386 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #386 (line in Coconut source)

        if TYPE_CHECKING:  #386 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #386 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #386 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #386 (line in Coconut source)
        if not _coconut_match_check_8:  #388 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #388 (line in Coconut source)
            if TYPE_CHECKING:  #388 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #388 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #388 (line in Coconut source)
                _coconut_match_set_name_released = _coconut_sentinel  #388 (line in Coconut source)
                t = _coconut_sentinel  #388 (line in Coconut source)
                x = _coconut_sentinel  #388 (line in Coconut source)
                released = _coconut_sentinel  #388 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("t" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("released" in _coconut_match_kwargs)):  #388 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_args[0]  #388 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1]  #388 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("released")  #388 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_73, Just):  #388 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_73, Just, 'Just', 1)  # type: _coconut_matched_fields  #388 (line in Coconut source)
                    _coconut_match_set_name_released = _coconut_match_temp_74  #388 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #388 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_75[0]  #388 (line in Coconut source)
                        if not _coconut_match_kwargs:  #388 (line in Coconut source)
                            _coconut_match_check_8 = True  #388 (line in Coconut source)
            if _coconut_match_check_8:  #388 (line in Coconut source)
                t = _coconut_match_set_name_t  #388 (line in Coconut source)
                x = _coconut_match_set_name_x  #388 (line in Coconut source)
                released = _coconut_match_set_name_released  #388 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(lambda y: (x, y), _restored(t, released))  #388 (line in Coconut source)

        if not _coconut_match_check_8:  #389 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #389 (line in Coconut source)
            if TYPE_CHECKING:  #389 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #389 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #389 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_sentinel  #389 (line in Coconut source)
                _coconut_match_set_name_released = _coconut_sentinel  #389 (line in Coconut source)
                t = _coconut_sentinel  #389 (line in Coconut source)
                used = _coconut_sentinel  #389 (line in Coconut source)
                released = _coconut_sentinel  #389 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("t" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("used" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("released" in _coconut_match_kwargs)):  #389 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_args[0]  #389 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1]  #389 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("used")  #389 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("released")  #389 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, Nothing):  #389 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_76, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #389 (line in Coconut source)
                    _coconut_match_set_name_used = _coconut_match_temp_77  #389 (line in Coconut source)
                    _coconut_match_set_name_released = _coconut_match_temp_78  #389 (line in Coconut source)
                    if _coconut_match_temp_79 is not None:  #389 (line in Coconut source)
                        if not _coconut_match_kwargs:  #389 (line in Coconut source)
                            _coconut_match_check_8 = True  #389 (line in Coconut source)
            if _coconut_match_check_8:  #389 (line in Coconut source)
                t = _coconut_match_set_name_t  #389 (line in Coconut source)
                used = _coconut_match_set_name_used  #389 (line in Coconut source)
                released = _coconut_match_set_name_released  #389 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_restored(t, released), (lambda _: _restored(t, used)))  #389 (line in Coconut source)



        if _coconut_match_check_8 is False:  #386 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finish_layer:', _coconut_match_args, _coconut_match_kwargs)  #386 (line in Coconut source)




@_coconut_tco  #392 (line in Coconut source)
def bracket(acquire: T.Any, release: _coconut.typing.Callable[[T.Any], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #392 (line in Coconut source)
    """
    bracket :: MonadMask m => m a -> (a -> m c) -> (a -> m b) -> m b
    -- releases what it acquires however the use ends
    """  #396 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), generalBracket(acquire, lambda x, _: release(x), use))  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket)  #392 (line in Coconut source)


@_coconut_tco  #400 (line in Coconut source)
def bracket_(before: T.Any, after: T.Any, m: T.Any) -> T.Any:  #400 (line in Coconut source)
    """
    bracket_ :: MonadMask m => m a -> m c -> m b -> m b
    """  #403 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(before, lambda _: after, lambda _: m)  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket_)  #400 (line in Coconut source)


@_coconut_tco  #407 (line in Coconut source)
def finally_(m: T.Any, finalizer: T.Any) -> T.Any:  #407 (line in Coconut source)
    """
    finally :: MonadMask m => m a -> m b -> m a
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of(bracket_)(pure(()), finalizer, m if (defines)(m, "__bind__") else noInstance("MonadMask", m))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finally_)  #407 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def bracketOnError(acquire: T.Any, release: _coconut.typing.Callable[[T.Any], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #414 (line in Coconut source)
    """
    bracketOnError :: MonadMask m => m a -> (a -> m c) -> (a -> m b) -> m b
    -- like bracket, but only releases if the use fails in some way
    """  #418 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), generalBracket(  #419 (line in Coconut source)
        acquire, lambda x, exited: pure(()) if (isinstance)(exited, ExitCaseSuccess) else release(x), use))  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketOnError)  #414 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def onError(m: T.Any, handler: T.Any) -> T.Any:  #424 (line in Coconut source)
    """
    onError :: MonadMask m => m a -> m b -> m a
    -- runs handler if m fails in any way (onException ignores failures that
    --  aren't exceptions, such as throwE in an ExceptT)
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of(bracketOnError)(pure(()), lambda _: handler, lambda _: m)  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onError)  #424 (line in Coconut source)


__all__ = [  #433 (line in Coconut source)
    "MonadThrow",  #434 (line in Coconut source)
    "throwM",  #435 (line in Coconut source)
    "MonadCatch",  #436 (line in Coconut source)
    "catch",  #437 (line in Coconut source)
    "handle",  #438 (line in Coconut source)
    "catchAll",  #439 (line in Coconut source)
    "handleAll",  #440 (line in Coconut source)
    "catchIOError",  #441 (line in Coconut source)
    "handleIOError",  #442 (line in Coconut source)
    "catchJust",  #443 (line in Coconut source)
    "handleJust",  #444 (line in Coconut source)
    "catchIf",  #445 (line in Coconut source)
    "handleIf",  #446 (line in Coconut source)
    "try_",  #447 (line in Coconut source)
    "tryJust",  #448 (line in Coconut source)
    "Handler",  #449 (line in Coconut source)
    "catches",  #450 (line in Coconut source)
    "onException",  #451 (line in Coconut source)
    "MonadMask",  #452 (line in Coconut source)
    "mask",  #453 (line in Coconut source)
    "mask_",  #454 (line in Coconut source)
    "uninterruptibleMask",  #455 (line in Coconut source)
    "uninterruptibleMask_",  #456 (line in Coconut source)
    "ExitCase",  #457 (line in Coconut source)
    "ExitCaseSuccess",  #458 (line in Coconut source)
    "ExitCaseException",  #459 (line in Coconut source)
    "ExitCaseAbort",  #460 (line in Coconut source)
    "generalBracket",  #461 (line in Coconut source)
    "bracket",  #462 (line in Coconut source)
    "bracket_",  #463 (line in Coconut source)
    "finally_",  #464 (line in Coconut source)
    "bracketOnError",  #465 (line in Coconut source)
    "onError",  #466 (line in Coconut source)
    "SomeException",  #467 (line in Coconut source)
    "IOError",  #468 (line in Coconut source)
    "toException",  #469 (line in Coconut source)
    "fromException",  #470 (line in Coconut source)
    "displayException"]  #471 (line in Coconut source)
