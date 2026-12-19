#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7ed2c126

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../../prelude-source/Control/Monad/Except.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Except: the MonadError class (as in Haskell's mtl), whose
throwError and catchError work in any monad that can fail with an error:

    Either e          throwError(e) == Left(e)
    Maybe             throwError(()) == Nothing
    IO                throwError(exc) raises exc (a string raises userError)
    Expected          throwError(exc) == Expected(error=exc)
    ExceptT e m       throwError(e) == throwE(e)
    StateT, ReaderT, WriterT over a MonadError: lifted to the inner monad

Instances: a static __throwError__(err) method and a __catchError__(self,
handler) method; transformers without __throwError__ lift it with __lift__.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

from prelude.base.types import Either  #18 (line in Coconut source)
from prelude.base.types import Left  #18 (line in Coconut source)
from prelude.base.types import Right  #18 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Nothing  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.base.types import either  #18 (line in Coconut source)
from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.classes import bind  #19 (line in Coconut source)
from prelude.base.classes import asTypeOf  #19 (line in Coconut source)
from prelude.base.classes import Polymorphic  #19 (line in Coconut source)
from prelude.base.classes import Pure  #19 (line in Coconut source)
from prelude.base.classes import Deferred  #19 (line in Coconut source)
from prelude.base.classes import is_expected  #19 (line in Coconut source)
from prelude.base.io import IO  #29 (line in Coconut source)
from prelude.base.io import unIO  #29 (line in Coconut source)
from prelude.base.io import ioError  #29 (line in Coconut source)
from prelude.base.io import userError  #29 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import ExceptT  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import withExceptT  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import mapExceptT  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import except_  # NOQA (re-exported)  #30 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def _throw_as(err: T.Any, example: T.Any) -> T.Any:  #39 (line in Coconut source)
    if (hasattr)(example, "__throwError__"):  #40 (line in Coconut source)
        return _coconut_tail_call(example.__throwError__, err)  #41 (line in Coconut source)
    if (isinstance)(example, (Left, Right)):  #42 (line in Coconut source)
        return _coconut_tail_call(Left, err)  #43 (line in Coconut source)
    if (isinstance)(example, (Just, Nothing)):  #44 (line in Coconut source)
        return nothing  #45 (line in Coconut source)
    if (isinstance)(example, IO):  #46 (line in Coconut source)
        return _coconut_tail_call(ioError, err if (isinstance)(err, BaseException) else userError(str(err)))  #47 (line in Coconut source)
    if is_expected(example):  #48 (line in Coconut source)
        return _coconut_tail_call(type(example), error=err)  #49 (line in Coconut source)
    if (hasattr)(example, "__lift__"):  #50 (line in Coconut source)
        return _coconut_tail_call(example.__lift__, ThrowError(err))  #51 (line in Coconut source)
    raise TypeError("no MonadError instance for {_coconut_format_0}".format(_coconut_format_0=(type(example).__name__)))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw_as)  #39 (line in Coconut source)


class ThrowError(_coconut.collections.namedtuple("ThrowError", ('err',)), Polymorphic):  #55 (line in Coconut source)
    """
    throwError(err) before it knows what MonadError it's in; resolved
    using the __throwError__ method (see asTypeOf)
    """  #59 (line in Coconut source)

    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('err',)  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

    @_coconut_tco  #61 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #61 (line in Coconut source)
        return _coconut_tail_call(_throw_as, self.err, example)  #61 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #63 (line in Coconut source)
        return self  #63 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #65 (line in Coconut source)
        return self  #65 (line in Coconut source)


    def __repr__(self) -> str:  #67 (line in Coconut source)
        return "throwError(" + repr(self.err) + ")"  #67 (line in Coconut source)



@_coconut_tco  #70 (line in Coconut source)
def throwError(err: T.Any) -> T.Any:  #70 (line in Coconut source)
    """
    throwError :: MonadError e m => e -> m a
    """  #73 (line in Coconut source)
    return _coconut_tail_call(ThrowError, err)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwError)  #70 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _catch_io(m: IO, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #77 (line in Coconut source)
    return _coconut_tail_call(safe_call(unIO, m).handle(Exception, lambda e: unIO((asTypeOf)(handler(e), m))).unwrap)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch_io)  #77 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def catchError(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #81 (line in Coconut source)
    """
    catchError :: MonadError e m => m a -> (e -> m a) -> m a
    -- runs handler on the error if m fails with one (catchError is
    --  overridden by the __catchError__ method)
    """  #86 (line in Coconut source)
    _coconut_match_to_0 = m  #87 (line in Coconut source)
    _coconut_match_check_0 = False  #87 (line in Coconut source)
    if TYPE_CHECKING:  #87 (line in Coconut source)
        err = _coconut_sentinel  #87 (line in Coconut source)
    _coconut_match_temp_0 = ThrowError  #87 (line in Coconut source)
    _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_0, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_0)  #87 (line in Coconut source)
    _coconut_match_check_0 = True  #87 (line in Coconut source)
    if _coconut_match_check_0:  #87 (line in Coconut source)
        _coconut_match_check_0 = False  #87 (line in Coconut source)
        if not _coconut_match_check_0:  #87 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #87 (line in Coconut source)
            if (_coconut_match_temp_1) and (_coconut.isinstance(_coconut_match_to_0, ThrowError)):  #87 (line in Coconut source)
                if TYPE_CHECKING:  #87 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_to_0  #87 (line in Coconut source)
                else:  #87 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_tuple_getitem(_coconut_match_to_0, _coconut_all_fields)  #87 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_2) >= 1:  #87 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_2[0]  #87 (line in Coconut source)
                    _coconut_match_temp_3 = (_coconut.len(_coconut_match_temp_2) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_2) <= _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_2[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_2) == 1  #87 (line in Coconut source)
                    if _coconut_match_temp_3:  #87 (line in Coconut source)
                        _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                if _coconut_match_set_name_err is not _coconut_sentinel:  #87 (line in Coconut source)
                    err = _coconut_match_set_name_err  #87 (line in Coconut source)

        if not _coconut_match_check_0 and not TYPE_CHECKING:  #87 (line in Coconut source)
            if (not _coconut_match_temp_1) and (_coconut.isinstance(_coconut_match_to_0, ThrowError)):  #87 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_self_match(ThrowError, _coconut_match_to_0)  # type: _coconut.bool  #87 (line in Coconut source)
                _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                _coconut_match_check_0 = False  #87 (line in Coconut source)
                if not _coconut_match_check_0 and not TYPE_CHECKING:  #87 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_sentinel  #87 (line in Coconut source)
                    if _coconut_match_temp_4:  #87 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_to_0  #87 (line in Coconut source)
                        _coconut_match_check_0 = True  #87 (line in Coconut source)
                    if _coconut_match_check_0:  #87 (line in Coconut source)
                        if _coconut_match_set_name_err is not _coconut_sentinel:  #87 (line in Coconut source)
                            err = _coconut_match_set_name_err  #87 (line in Coconut source)

                if not _coconut_match_check_0:  #87 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_sentinel  #87 (line in Coconut source)
                    if not _coconut_match_temp_4:  #87 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut.getattr(ThrowError, '__match_args__', ())  # type: _coconut.typing.Any  #87 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple):  #87 (line in Coconut source)
                            raise _coconut.TypeError("ThrowError.__match_args__ must be a tuple")  #87 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_5) < 1:  #87 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'ThrowError' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #87 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_5[0], _coconut_sentinel)  #87 (line in Coconut source)
                        if _coconut_match_temp_6 is not _coconut_sentinel:  #87 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_6  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
                    if _coconut_match_check_0:  #87 (line in Coconut source)
                        if _coconut_match_set_name_err is not _coconut_sentinel:  #87 (line in Coconut source)
                            err = _coconut_match_set_name_err  #87 (line in Coconut source)




    if _coconut_match_check_0:  #87 (line in Coconut source)
        return _coconut_tail_call(handler, err)  #88 (line in Coconut source)
    if (isinstance)(m, Pure):  #89 (line in Coconut source)
        return m  #90 (line in Coconut source)
    if (isinstance)(m, Polymorphic):  #91 (line in Coconut source)
        return _coconut_tail_call(Deferred, m, _coconut_complex_partial(catchError, {1: handler}, 2, ()))  #92 (line in Coconut source)
    if (hasattr)(m, "__catchError__"):  #93 (line in Coconut source)
        return _coconut_tail_call(m.__catchError__, handler)  #94 (line in Coconut source)
    if (isinstance)(m, (Left, Right)):  #95 (line in Coconut source)
        if (isinstance)(m, Left):  #96 (line in Coconut source)
            return _coconut_tail_call(handler, m.x)  #96 (line in Coconut source)
        return m  #96 (line in Coconut source)
    if (isinstance)(m, (Just, Nothing)):  #97 (line in Coconut source)
        if (isinstance)(m, Nothing):  #98 (line in Coconut source)
            return _coconut_tail_call(handler, ())  #98 (line in Coconut source)
        return m  #98 (line in Coconut source)
    if (isinstance)(m, IO):  #99 (line in Coconut source)
        return _coconut_tail_call(IO, lambda: _catch_io(m, handler))  #100 (line in Coconut source)
    if is_expected(m):  #101 (line in Coconut source)
        if m:  #102 (line in Coconut source)
            return m  #102 (line in Coconut source)
        return _coconut_tail_call(handler, m.error)  #102 (line in Coconut source)
    raise TypeError("no MonadError instance for {_coconut_format_0}".format(_coconut_format_0=(type(m).__name__)))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchError)  #81 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def handleError(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #106 (line in Coconut source)
    """
    handleError :: MonadError e m => (e -> m a) -> m a -> m a
    """  #109 (line in Coconut source)
    return _coconut_tail_call(catchError, m, handler)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleError)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def liftEither(e: Either[T.Any, T.Any]) -> T.Any:  #113 (line in Coconut source)
    """
    liftEither :: MonadError e m => Either e a -> m a
    """  #116 (line in Coconut source)
    return _coconut_tail_call(either, throwError, pure, e)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftEither)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def tryError(m: T.Any) -> T.Any:  #120 (line in Coconut source)
    """
    tryError :: MonadError e m => m a -> m (Either e a)
    """  #123 (line in Coconut source)
    return _coconut_tail_call(catchError, fmap(Right, m), lambda e: pure(Left(e)))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryError)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def withError(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #127 (line in Coconut source)
    """
    withError :: MonadError e m => (e -> e) -> m a -> m a
    """  #130 (line in Coconut source)
    return _coconut_tail_call(catchError, m, lambda e: throwError(func(e)))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withError)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def mapError(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #134 (line in Coconut source)
    """
    mapError :: (MonadError e m, MonadError e' n) => (m (Either e a) -> n (Either e' b)) -> m a -> n b
    """  #137 (line in Coconut source)
    return _coconut_tail_call((bind), func(tryError(m)), liftEither)  #138 (line in Coconut source)


# Except e = ExceptT e Identity:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapError)  #134 (line in Coconut source)


Except = ExceptT  #143 (line in Coconut source)


def runExcept(m: T.Any) -> Either[T.Any, T.Any]:  #146 (line in Coconut source)
    """
    runExcept :: Except e a -> Either e a
    """  #149 (line in Coconut source)
    result = runExceptT(m)  #150 (line in Coconut source)
    _coconut_match_to_1 = result  #151 (line in Coconut source)
    _coconut_match_check_1 = False  #151 (line in Coconut source)
    if TYPE_CHECKING:  #151 (line in Coconut source)
        ea = _coconut_sentinel  #151 (line in Coconut source)
    _coconut_match_temp_7 = Pure  #151 (line in Coconut source)
    _coconut_match_temp_8 = _coconut.getattr(_coconut_match_temp_7, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_7)  #151 (line in Coconut source)
    _coconut_match_check_1 = True  #151 (line in Coconut source)
    if _coconut_match_check_1:  #151 (line in Coconut source)
        _coconut_match_check_1 = False  #151 (line in Coconut source)
        if not _coconut_match_check_1 and not TYPE_CHECKING:  #151 (line in Coconut source)
            _coconut_match_set_name_ea = _coconut_sentinel  #151 (line in Coconut source)
            if (_coconut_match_temp_8) and (_coconut.isinstance(_coconut_match_to_1, Pure)):  #151 (line in Coconut source)
                if TYPE_CHECKING:  #151 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_to_1  #151 (line in Coconut source)
                else:  #151 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_tuple_getitem(_coconut_match_to_1, _coconut_all_fields)  #151 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_9) >= 1:  #151 (line in Coconut source)
                    _coconut_match_set_name_ea = _coconut_match_temp_9[0]  #151 (line in Coconut source)
                    _coconut_match_temp_10 = (_coconut.len(_coconut_match_temp_9) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_9) <= _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_9[i] == _coconut.getattr(_coconut_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_9) == 1  #151 (line in Coconut source)
                    if _coconut_match_temp_10:  #151 (line in Coconut source)
                        _coconut_match_check_1 = True  #151 (line in Coconut source)
            if _coconut_match_check_1:  #151 (line in Coconut source)
                if _coconut_match_set_name_ea is not _coconut_sentinel:  #151 (line in Coconut source)
                    ea = _coconut_match_set_name_ea  #151 (line in Coconut source)

        if not _coconut_match_check_1:  #151 (line in Coconut source)
            if (not _coconut_match_temp_8) and (_coconut.isinstance(_coconut_match_to_1, Pure)):  #151 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_self_match(Pure, _coconut_match_to_1)  # type: _coconut.bool  #151 (line in Coconut source)
                _coconut_match_check_1 = True  #151 (line in Coconut source)
            if _coconut_match_check_1:  #151 (line in Coconut source)
                _coconut_match_check_1 = False  #151 (line in Coconut source)
                if not _coconut_match_check_1 and not TYPE_CHECKING:  #151 (line in Coconut source)
                    _coconut_match_set_name_ea = _coconut_sentinel  #151 (line in Coconut source)
                    if _coconut_match_temp_11:  #151 (line in Coconut source)
                        _coconut_match_set_name_ea = _coconut_match_to_1  #151 (line in Coconut source)
                        _coconut_match_check_1 = True  #151 (line in Coconut source)
                    if _coconut_match_check_1:  #151 (line in Coconut source)
                        if _coconut_match_set_name_ea is not _coconut_sentinel:  #151 (line in Coconut source)
                            ea = _coconut_match_set_name_ea  #151 (line in Coconut source)

                if not _coconut_match_check_1:  #151 (line in Coconut source)
                    _coconut_match_set_name_ea = _coconut_sentinel  #151 (line in Coconut source)
                    if not _coconut_match_temp_11:  #151 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #151 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_12, _coconut.tuple):  #151 (line in Coconut source)
                            raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #151 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_12) < 1:  #151 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_12),))  #151 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut.getattr(_coconut_match_to_1, _coconut_match_temp_12[0], _coconut_sentinel)  #151 (line in Coconut source)
                        if _coconut_match_temp_13 is not _coconut_sentinel:  #151 (line in Coconut source)
                            _coconut_match_set_name_ea = _coconut_match_temp_13  #151 (line in Coconut source)
                            _coconut_match_check_1 = True  #151 (line in Coconut source)
                    if _coconut_match_check_1:  #151 (line in Coconut source)
                        if _coconut_match_set_name_ea is not _coconut_sentinel:  #151 (line in Coconut source)
                            ea = _coconut_match_set_name_ea  #151 (line in Coconut source)




    if _coconut_match_check_1:  #151 (line in Coconut source)
        return ea  #152 (line in Coconut source)
    return result  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runExcept)  #146 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def withExcept(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ExceptT:  #156 (line in Coconut source)
    """
    withExcept :: (e -> e') -> Except e a -> Except e' a
    """  #159 (line in Coconut source)
    return _coconut_tail_call(withExceptT, func, m)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withExcept)  #156 (line in Coconut source)


__all__ = ["ThrowError", "throwError", "catchError", "handleError", "liftEither", "tryError", "withError", "mapError", "Except", "ExceptT", "runExcept", "runExceptT", "withExcept", "withExceptT", "mapExceptT", "except_"]  #163 (line in Coconut source)
