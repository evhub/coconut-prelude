#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x44075e0c

# Compiled with Coconut version 3.4.0-post_dev4
# This file was compiled from ../../prelude-source/base/classes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The core type class machinery of coconut-prelude.

Haskell's type classes are implemented as functions that dispatch on magic
methods, falling back on sensible default instances for Python's built-in
types. To make a type an instance of a class, define the corresponding magic
methods on it:

    Functor       __fmap__(self, func)            (Coconut's own fmap protocol)
    Applicative   __pure__(x) [static], __ap__(self, other) [optional]
    Monad         __bind__(self, func) or __join__(self)
    MonadFail     __fail__(msg) [static]
    MonadError    __throwError__(err) [static], __catchError__(self, handler)
                  (see Control.Monad.Except)
    MonadState    __state__(func) [static] (see Control.Monad.State.Class)
    MonadReader   __reader__(func) [static], __local__(self, func)
    MonadWriter   __writer__(aw) [static], __listen__(self), __pass__(self)
    Semigroup     __mappend__(self, other)
    Monoid        __mempty__() [static]
    Alternative   __empty__() [static], __alt__(self, other)
    Foldable      __toList__(self) [optional; defaults to __iter__]
    Traversable   __traverse__(self, func)

Haskell's return-type polymorphism (pure, return_, fail, mempty, empty) is
implemented with placeholder values (instances of Polymorphic) that become
values of the right type as soon as they meet a value of that type (see
asTypeOf). For example, mappend(Just([1]), mempty) == Just([1]) and
Just(1) `bind` (x => pure(x + 1)) == Just(2).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev4', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #31 (line in Coconut source)
    import typing as T  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    try:  #31 (line in Coconut source)
        T = _coconut.typing  #31 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #31 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #31 (line in Coconut source)
from collections.abc import Iterable as _Iterable  #32 (line in Coconut source)
from collections.abc import Iterator as _Iterator  #32 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #32 (line in Coconut source)


# Coconut's built-in fmap, before we shadow it
_builtin_fmap: T.Any = fmap  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)


# Bottom:
bot: T.Any = T.cast(T.Any, ...)  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)


# Placeholders for return-type polymorphism:


class Polymorphic():  #50 (line in Coconut source)
    """
    Base class of the placeholder values pure(x), fail(msg), mempty, and
    empty, whose concrete type is decided by the values they are combined with.
    """  #54 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)

    def resolve_as(self, example: T.Any) -> T.Any:  #57 (line in Coconut source)
        """Convert this placeholder into a value of the same type as example."""  #58 (line in Coconut source)
        raise NotImplementedError  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #59 (line in Coconut source)

def _type_of(example: T.Any) -> type:  #62 (line in Coconut source)
    return example if (isinstance)(example, type) else type(example)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_of)  #62 (line in Coconut source)


def _is_plain_tuple(example: T.Any) -> bool:  #66 (line in Coconut source)
    return _type_of(example) is tuple  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_plain_tuple)  #66 (line in Coconut source)


def _is_function(obj: T.Any) -> bool:  #70 (line in Coconut source)
    """Whether obj should get the function (reader) instances."""  #71 (line in Coconut source)
    return callable(obj) and not (isinstance)(obj, (_Iterable, Polymorphic))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_function)  #70 (line in Coconut source)


def _is_subtype(example: T.Any, classes: _coconut.typing.Union[type, T.Tuple[type, ...]]) -> bool:  #75 (line in Coconut source)
    return (issubclass)(_type_of(example), classes)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subtype)  #75 (line in Coconut source)


if TYPE_CHECKING:  #79 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    def rebuild(example: T.Any, items: _coconut.typing.Iterable[T.Any]) -> T.Any:  #79 (line in Coconut source)
        """Build a container like example (an instance or a type) holding items."""  #79 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    @_coconut_mark_as_match  #80 (line in Coconut source)
    def rebuild(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)
        """Build a container like example (an instance or a type) holding items."""  #79 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #79 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #79 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #79 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #79 (line in Coconut source)
        if TYPE_CHECKING:  #79 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #79 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #79 (line in Coconut source)
        if not _coconut_match_check_0:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #83 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #83 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #83 (line in Coconut source)
            if TYPE_CHECKING:  #83 (line in Coconut source)
                example = _coconut_sentinel  #83 (line in Coconut source)
                items = _coconut_sentinel  #83 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #83 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #83 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_0  #83 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_1  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #83 (line in Coconut source)
                    example = _coconut_match_set_name_example  #83 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #83 (line in Coconut source)
                    items = _coconut_match_set_name_items  #83 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_subtype(example, str)):  #83 (line in Coconut source)
                _coconut_match_check_0 = False  #83 (line in Coconut source)

            if _coconut_match_check_0:  #83 (line in Coconut source)

                    if TYPE_CHECKING:  #83 (line in Coconut source)
                        assert _is_subtype(example, str)  #83 (line in Coconut source)
                    chars = tuple(items)  #84 (line in Coconut source)
                    return "".join(chars) if all(((isinstance)(c, str) and len(c) == 1 for c in chars)) else list(chars)  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #86 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #86 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #86 (line in Coconut source)
                example = _coconut_sentinel  #86 (line in Coconut source)
                items = _coconut_sentinel  #86 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #86 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #86 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_2  #86 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_3  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #86 (line in Coconut source)
                    example = _coconut_match_set_name_example  #86 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #86 (line in Coconut source)
                    items = _coconut_match_set_name_items  #86 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_subtype(example, (bytes, bytearray))):  #86 (line in Coconut source)
                _coconut_match_check_0 = False  #86 (line in Coconut source)

            if _coconut_match_check_0:  #86 (line in Coconut source)

                    if TYPE_CHECKING:  #86 (line in Coconut source)
                        assert _is_subtype(example, (bytes, bytearray))  #86 (line in Coconut source)
                    byte_values = tuple(items)  #87 (line in Coconut source)
                    if not all(((isinstance)(b, int) and 0 <= b < 256 for b in byte_values)):  #88 (line in Coconut source)
                        return list(byte_values)  #88 (line in Coconut source)
                    if _is_subtype(example, bytearray):  #88 (line in Coconut source)
                        return _coconut_tail_call_of(bytearray)(byte_values)  #88 (line in Coconut source)
                    return bytes(byte_values)  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #93 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #93 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #93 (line in Coconut source)
            if TYPE_CHECKING:  #93 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #93 (line in Coconut source)
                example = _coconut_sentinel  #93 (line in Coconut source)
                items = _coconut_sentinel  #93 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #93 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #93 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  #93 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_5  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #93 (line in Coconut source)
                    example = _coconut_match_set_name_example  #93 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #93 (line in Coconut source)
                    items = _coconut_match_set_name_items  #93 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_subtype(example, range)):  #93 (line in Coconut source)
                _coconut_match_check_0 = False  #93 (line in Coconut source)

            if _coconut_match_check_0:  #93 (line in Coconut source)

                    if TYPE_CHECKING:  #93 (line in Coconut source)
                        assert _is_subtype(example, range)  #93 (line in Coconut source)
                    return list(items)  #93 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  # type: ignore  #94 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  # type: ignore  #94 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  # type: ignore  #94 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #94 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #94 (line in Coconut source)
                example = _coconut_sentinel  # type: ignore  #94 (line in Coconut source)
                items = _coconut_sentinel  # type: ignore  #94 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  # type: ignore  #94 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  # type: ignore  #94 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  # type: ignore  #94 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_6  # type: ignore  #94 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_7  # type: ignore  #94 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #94 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #94 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #94 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  # type: ignore  #94 (line in Coconut source)
                    example = _coconut_match_set_name_example  # type: ignore  #94 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  # type: ignore  #94 (line in Coconut source)
                    items = _coconut_match_set_name_items  # type: ignore  #94 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_subtype(example, _Mapping)):  # type: ignore  #94 (line in Coconut source)
                _coconut_match_check_0 = False  # type: ignore  #94 (line in Coconut source)

            if _coconut_match_check_0:  # type: ignore  #94 (line in Coconut source)

                    if TYPE_CHECKING:  # type: ignore  #94 (line in Coconut source)
                        assert _is_subtype(example, _Mapping)  # type: ignore  #94 (line in Coconut source)
                    return _coconut_tail_call_of(_type_of(example))(items)  # type: ignore  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #95 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #95 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #95 (line in Coconut source)
                example = _coconut_sentinel  #95 (line in Coconut source)
                items = _coconut_sentinel  #95 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #95 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #95 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_8  #95 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_9  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_0 = True  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #95 (line in Coconut source)
                    example = _coconut_match_set_name_example  #95 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #95 (line in Coconut source)
                    items = _coconut_match_set_name_items  #95 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_subtype(example, _Iterator) or not _is_subtype(example, _Iterable)):  #95 (line in Coconut source)
                _coconut_match_check_0 = False  #95 (line in Coconut source)

            if _coconut_match_check_0:  #95 (line in Coconut source)

                    if TYPE_CHECKING:  #95 (line in Coconut source)
                        assert _is_subtype(example, _Iterator) or not _is_subtype(example, _Iterable)  #95 (line in Coconut source)
                    return iter(tuple(items))  #95 (line in Coconut source)

        if not _coconut_match_check_0:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #96 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #96 (line in Coconut source)
                example = _coconut_sentinel  #96 (line in Coconut source)
                items = _coconut_sentinel  #96 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #96 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #96 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_10  #96 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_11  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #96 (line in Coconut source)
                    example = _coconut_match_set_name_example  #96 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #96 (line in Coconut source)
                    items = _coconut_match_set_name_items  #96 (line in Coconut source)

            if _coconut_match_check_0:  #96 (line in Coconut source)

                    return makedata(_type_of(example), *items, fallback_to_init=True)  #96 (line in Coconut source)



        if _coconut_match_check_0 is False:  #79 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rebuild:', _coconut_match_args)  #79 (line in Coconut source)




def _no_instance(cls_name: str, example: T.Any) -> T.NoReturn:  #99 (line in Coconut source)
    raise TypeError("no " + cls_name + " instance for " + repr(_type_of(example)))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_instance)  #99 (line in Coconut source)


def is_expected(x: T.Any) -> bool:  #103 (line in Coconut source)
    """
    Whether x is a Coconut Expected. Each separately compiled Coconut package
    has its own Expected class, so this recognizes any of them by interface.
    """  #107 (line in Coconut source)
    return (isinstance)(x, Expected) or (type(x).__name__ == "Expected" and (hasattr)(x, "and_then") and (hasattr)(x, "result_or_else"))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_expected)  #103 (line in Coconut source)


def _function_value(example: T.Any) -> bool:  #115 (line in Coconut source)
    """Whether example is a function (rather than a type), for the function instances."""  #116 (line in Coconut source)
    return _is_function(example) and not (isinstance)(example, type)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_value)  #115 (line in Coconut source)


def _iterable_like(example: T.Any) -> bool:  #120 (line in Coconut source)
    """Whether example is an iterable or an iterable type, for the list instances."""  #121 (line in Coconut source)
    return (isinstance)(example, _Iterable) or _is_subtype(example, _Iterable)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iterable_like)  #120 (line in Coconut source)


if TYPE_CHECKING:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def pure_as(x: T.Any, example: T.Any) -> T.Any:  #125 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #125 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_mark_as_match  #126 (line in Coconut source)
    def pure_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #125 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #125 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #125 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #125 (line in Coconut source)
        if TYPE_CHECKING:  #125 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #125 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #125 (line in Coconut source)
        if not _coconut_match_check_1:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #128 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #128 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                x = _coconut_sentinel  #128 (line in Coconut source)
                example = _coconut_sentinel  #128 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #128 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #128 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #128 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_13  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_1 = True  #128 (line in Coconut source)
            if _coconut_match_check_1:  #128 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #128 (line in Coconut source)
                    x = _coconut_match_set_name_x  #128 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #128 (line in Coconut source)
                    example = _coconut_match_set_name_example  #128 (line in Coconut source)
            if _coconut_match_check_1 and not ((hasattr)(example, "__pure__")):  #128 (line in Coconut source)
                _coconut_match_check_1 = False  #128 (line in Coconut source)

            if _coconut_match_check_1:  #128 (line in Coconut source)

                    if TYPE_CHECKING:  #128 (line in Coconut source)
                        assert (hasattr)(example, "__pure__")  #128 (line in Coconut source)
                    return _coconut_tail_call_of(example.__pure__)(x)  #128 (line in Coconut source)

        if not _coconut_match_check_1:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #129 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #129 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #129 (line in Coconut source)
                x = _coconut_sentinel  #129 (line in Coconut source)
                example = _coconut_sentinel  #129 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #129 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #129 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_15):  #129 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #129 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_15  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_1 = True  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #129 (line in Coconut source)
                    x = _coconut_match_set_name_x  #129 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #129 (line in Coconut source)
                    example = _coconut_match_set_name_example  #129 (line in Coconut source)

            if _coconut_match_check_1:  #129 (line in Coconut source)

                    return _coconut_tail_call_of(type(example))(x)  #129 (line in Coconut source)

        if not _coconut_match_check_1:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #130 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #130 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #130 (line in Coconut source)
                x = _coconut_sentinel  #130 (line in Coconut source)
                example = _coconut_sentinel  #130 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #130 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #130 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #130 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_17  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_1 = True  #130 (line in Coconut source)
            if _coconut_match_check_1:  #130 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #130 (line in Coconut source)
                    x = _coconut_match_set_name_x  #130 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #130 (line in Coconut source)
                    example = _coconut_match_set_name_example  #130 (line in Coconut source)
            if _coconut_match_check_1 and not (example is Expected):  #130 (line in Coconut source)
                _coconut_match_check_1 = False  #130 (line in Coconut source)

            if _coconut_match_check_1:  #130 (line in Coconut source)

                    if TYPE_CHECKING:  #130 (line in Coconut source)
                        assert example is Expected  #130 (line in Coconut source)
                    return _coconut_tail_call_of(Expected)(x)  #130 (line in Coconut source)

        if not _coconut_match_check_1:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #131 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #131 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #131 (line in Coconut source)
                x = _coconut_sentinel  #131 (line in Coconut source)
                example = _coconut_sentinel  #131 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #131 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #131 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_19):  #131 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #131 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_19  #131 (line in Coconut source)
                    if not _coconut_match_kwargs:  #131 (line in Coconut source)
                        _coconut_match_check_1 = True  #131 (line in Coconut source)
            if _coconut_match_check_1:  #131 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #131 (line in Coconut source)
                    x = _coconut_match_set_name_x  #131 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #131 (line in Coconut source)
                    example = _coconut_match_set_name_example  #131 (line in Coconut source)

            if _coconut_match_check_1:  #131 (line in Coconut source)

                    return const(x)  #131 (line in Coconut source)

        if not _coconut_match_check_1:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #132 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #132 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #132 (line in Coconut source)
                x = _coconut_sentinel  #132 (line in Coconut source)
                example = _coconut_sentinel  #132 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #132 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #132 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_21):  #132 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #132 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_21  #132 (line in Coconut source)
                    if not _coconut_match_kwargs:  #132 (line in Coconut source)
                        _coconut_match_check_1 = True  #132 (line in Coconut source)
            if _coconut_match_check_1:  #132 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #132 (line in Coconut source)
                    x = _coconut_match_set_name_x  #132 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #132 (line in Coconut source)
                    example = _coconut_match_set_name_example  #132 (line in Coconut source)

            if _coconut_match_check_1:  #132 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(example, (x,))  #132 (line in Coconut source)

        if not _coconut_match_check_1:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #133 (line in Coconut source)
            if TYPE_CHECKING:  #133 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #133 (line in Coconut source)
                example = _coconut_sentinel  #133 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #133 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_22  #133 (line in Coconut source)
                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                    _coconut_match_check_1 = True  #133 (line in Coconut source)
            if _coconut_match_check_1:  #133 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #133 (line in Coconut source)
                    example = _coconut_match_set_name_example  #133 (line in Coconut source)

            if _coconut_match_check_1:  #133 (line in Coconut source)

                    return _coconut_tail_call_of(_no_instance)("Applicative", example)  #133 (line in Coconut source)



        if _coconut_match_check_1 is False:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pure_as:', _coconut_match_args)  #125 (line in Coconut source)




if TYPE_CHECKING:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def fail_as(msg: str, example: T.Any) -> T.Any:  #136 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #136 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    @_coconut_mark_as_match  #137 (line in Coconut source)
    def fail_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #136 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #136 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #136 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #136 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #136 (line in Coconut source)
        if TYPE_CHECKING:  #136 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #136 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #136 (line in Coconut source)
        if not _coconut_match_check_2:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #139 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #139 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #139 (line in Coconut source)
            if TYPE_CHECKING:  #139 (line in Coconut source)
                msg = _coconut_sentinel  #139 (line in Coconut source)
                example = _coconut_sentinel  #139 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #139 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #139 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_23  #139 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_24  #139 (line in Coconut source)
                if not _coconut_match_kwargs:  #139 (line in Coconut source)
                    _coconut_match_check_2 = True  #139 (line in Coconut source)
            if _coconut_match_check_2:  #139 (line in Coconut source)
                if _coconut_match_set_name_msg is not _coconut_sentinel:  #139 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #139 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #139 (line in Coconut source)
                    example = _coconut_match_set_name_example  #139 (line in Coconut source)
            if _coconut_match_check_2 and not ((hasattr)(example, "__fail__")):  #139 (line in Coconut source)
                _coconut_match_check_2 = False  #139 (line in Coconut source)

            if _coconut_match_check_2:  #139 (line in Coconut source)

                    if TYPE_CHECKING:  #139 (line in Coconut source)
                        assert (hasattr)(example, "__fail__")  #139 (line in Coconut source)
                    return _coconut_tail_call_of(example.__fail__)(msg)  #139 (line in Coconut source)

        if not _coconut_match_check_2:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #140 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #140 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #140 (line in Coconut source)
                msg = _coconut_sentinel  #140 (line in Coconut source)
                example = _coconut_sentinel  #140 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #140 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #140 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_26):  #140 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_25  #140 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_26  #140 (line in Coconut source)
                    if not _coconut_match_kwargs:  #140 (line in Coconut source)
                        _coconut_match_check_2 = True  #140 (line in Coconut source)
            if _coconut_match_check_2:  #140 (line in Coconut source)
                if _coconut_match_set_name_msg is not _coconut_sentinel:  #140 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #140 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #140 (line in Coconut source)
                    example = _coconut_match_set_name_example  #140 (line in Coconut source)

            if _coconut_match_check_2:  #140 (line in Coconut source)

                    return _coconut_tail_call_of(type(example))(error=ValueError(msg))  #140 (line in Coconut source)

        if not _coconut_match_check_2:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #141 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #141 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #141 (line in Coconut source)
                msg = _coconut_sentinel  #141 (line in Coconut source)
                example = _coconut_sentinel  #141 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #141 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #141 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_27  #141 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_28  #141 (line in Coconut source)
                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                    _coconut_match_check_2 = True  #141 (line in Coconut source)
            if _coconut_match_check_2:  #141 (line in Coconut source)
                if _coconut_match_set_name_msg is not _coconut_sentinel:  #141 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #141 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #141 (line in Coconut source)
                    example = _coconut_match_set_name_example  #141 (line in Coconut source)
            if _coconut_match_check_2 and not (example is Expected):  #141 (line in Coconut source)
                _coconut_match_check_2 = False  #141 (line in Coconut source)

            if _coconut_match_check_2:  #141 (line in Coconut source)

                    if TYPE_CHECKING:  #141 (line in Coconut source)
                        assert example is Expected  #141 (line in Coconut source)
                    return _coconut_tail_call_of(Expected)(error=ValueError(msg))  #141 (line in Coconut source)

        if not _coconut_match_check_2:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #142 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #142 (line in Coconut source)
            if TYPE_CHECKING:  #142 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #142 (line in Coconut source)
                example = _coconut_sentinel  #142 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #142 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_29):  #142 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_29  #142 (line in Coconut source)
                    if not _coconut_match_kwargs:  #142 (line in Coconut source)
                        _coconut_match_check_2 = True  #142 (line in Coconut source)
            if _coconut_match_check_2:  #142 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #142 (line in Coconut source)
                    example = _coconut_match_set_name_example  #142 (line in Coconut source)

            if _coconut_match_check_2:  #142 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(example, ())  #142 (line in Coconut source)

        if not _coconut_match_check_2:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #143 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #143 (line in Coconut source)
                msg = _coconut_sentinel  #143 (line in Coconut source)
            if (_coconut_match_args_len == 2) and ("msg" not in _coconut_match_kwargs):  #143 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #143 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_30  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_2 = True  #143 (line in Coconut source)
            if _coconut_match_check_2:  #143 (line in Coconut source)
                if _coconut_match_set_name_msg is not _coconut_sentinel:  #143 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #143 (line in Coconut source)

            if _coconut_match_check_2:  #143 (line in Coconut source)

                    raise ValueError(msg)  #144 (line in Coconut source)



        if _coconut_match_check_2 is False:  #136 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fail_as:', _coconut_match_args)  #136 (line in Coconut source)




if TYPE_CHECKING:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    def mempty_as(example: T.Any) -> T.Any:  #147 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #147 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    @_coconut_mark_as_match  #148 (line in Coconut source)
    def mempty_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #147 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #147 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #147 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #147 (line in Coconut source)
        if TYPE_CHECKING:  #147 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #147 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #147 (line in Coconut source)
        if not _coconut_match_check_3:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #150 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                example = _coconut_sentinel  #150 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #150 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_31  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_3 = True  #150 (line in Coconut source)
            if _coconut_match_check_3:  #150 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #150 (line in Coconut source)
                    example = _coconut_match_set_name_example  #150 (line in Coconut source)
            if _coconut_match_check_3 and not ((hasattr)(example, "__mempty__")):  #150 (line in Coconut source)
                _coconut_match_check_3 = False  #150 (line in Coconut source)

            if _coconut_match_check_3:  #150 (line in Coconut source)

                    if TYPE_CHECKING:  #150 (line in Coconut source)
                        assert (hasattr)(example, "__mempty__")  #150 (line in Coconut source)
                    return _coconut_tail_call_of(example.__mempty__)()  #150 (line in Coconut source)

        if not _coconut_match_check_3:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #151 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #151 (line in Coconut source)
                example = _coconut_sentinel  #151 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #151 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_32  #151 (line in Coconut source)
                if not _coconut_match_kwargs:  #151 (line in Coconut source)
                    _coconut_match_check_3 = True  #151 (line in Coconut source)
            if _coconut_match_check_3:  #151 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #151 (line in Coconut source)
                    example = _coconut_match_set_name_example  #151 (line in Coconut source)
            if _coconut_match_check_3 and not (example is None or example is type(None)):  #151 (line in Coconut source)
                _coconut_match_check_3 = False  #151 (line in Coconut source)

            if _coconut_match_check_3:  #151 (line in Coconut source)

                    if TYPE_CHECKING:  #151 (line in Coconut source)
                        assert example is None or example is type(None)  #151 (line in Coconut source)
                    return None  #151 (line in Coconut source)

        if not _coconut_match_check_3:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #152 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #152 (line in Coconut source)
            if TYPE_CHECKING:  #152 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #152 (line in Coconut source)
                example = _coconut_sentinel  #152 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #152 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_33  #152 (line in Coconut source)
                if not _coconut_match_kwargs:  #152 (line in Coconut source)
                    _coconut_match_check_3 = True  #152 (line in Coconut source)
            if _coconut_match_check_3:  #152 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #152 (line in Coconut source)
                    example = _coconut_match_set_name_example  #152 (line in Coconut source)
            if _coconut_match_check_3 and not (_is_plain_tuple(example) and not (isinstance)(example, type)):  #152 (line in Coconut source)
                _coconut_match_check_3 = False  #152 (line in Coconut source)

            if _coconut_match_check_3:  #152 (line in Coconut source)

                    if TYPE_CHECKING:  #152 (line in Coconut source)
                        assert _is_plain_tuple(example) and not (isinstance)(example, type)  #152 (line in Coconut source)
                    return tuple((mempty_as(x) for x in example))  #152 (line in Coconut source)

        if not _coconut_match_check_3:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #153 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #153 (line in Coconut source)
                example = _coconut_sentinel  #153 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #153 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_34):  #153 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_34  #153 (line in Coconut source)
                    if not _coconut_match_kwargs:  #153 (line in Coconut source)
                        _coconut_match_check_3 = True  #153 (line in Coconut source)
            if _coconut_match_check_3:  #153 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #153 (line in Coconut source)
                    example = _coconut_match_set_name_example  #153 (line in Coconut source)

            if _coconut_match_check_3:  #153 (line in Coconut source)

                    return const(mempty)  #153 (line in Coconut source)

        if not _coconut_match_check_3:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #154 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #154 (line in Coconut source)
                example = _coconut_sentinel  #154 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #154 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_35  #154 (line in Coconut source)
                if not _coconut_match_kwargs:  #154 (line in Coconut source)
                    _coconut_match_check_3 = True  #154 (line in Coconut source)
            if _coconut_match_check_3:  #154 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #154 (line in Coconut source)
                    example = _coconut_match_set_name_example  #154 (line in Coconut source)
            if _coconut_match_check_3 and not (_is_subtype(example, (bool, int, float, complex))):  #154 (line in Coconut source)
                _coconut_match_check_3 = False  #154 (line in Coconut source)

            if _coconut_match_check_3:  #154 (line in Coconut source)

                    if TYPE_CHECKING:  #154 (line in Coconut source)
                        assert _is_subtype(example, (bool, int, float, complex))  #154 (line in Coconut source)
                    raise TypeError("numbers have multiple Monoid instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #155 (line in Coconut source)

        if not _coconut_match_check_3:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #158 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #158 (line in Coconut source)
                example = _coconut_sentinel  #158 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #158 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_36):  #158 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_36  #158 (line in Coconut source)
                    if not _coconut_match_kwargs:  #158 (line in Coconut source)
                        _coconut_match_check_3 = True  #158 (line in Coconut source)
            if _coconut_match_check_3:  #158 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #158 (line in Coconut source)
                    example = _coconut_match_set_name_example  #158 (line in Coconut source)

            if _coconut_match_check_3:  #158 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(example, ())  #158 (line in Coconut source)

        if not _coconut_match_check_3:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #159 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #159 (line in Coconut source)
                example = _coconut_sentinel  #159 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #159 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_37  #159 (line in Coconut source)
                if not _coconut_match_kwargs:  #159 (line in Coconut source)
                    _coconut_match_check_3 = True  #159 (line in Coconut source)
            if _coconut_match_check_3:  #159 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #159 (line in Coconut source)
                    example = _coconut_match_set_name_example  #159 (line in Coconut source)

            if _coconut_match_check_3:  #159 (line in Coconut source)

                    return _coconut_tail_call_of(_no_instance)("Monoid", example)  #159 (line in Coconut source)



        if _coconut_match_check_3 is False:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mempty_as:', _coconut_match_args)  #147 (line in Coconut source)




if TYPE_CHECKING:  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    def empty_as(example: T.Any) -> T.Any:  #162 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #162 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #162 (line in Coconut source)
else:  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    @_coconut_mark_as_match  #163 (line in Coconut source)
    def empty_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #162 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #162 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #162 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #162 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #162 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #162 (line in Coconut source)
        if TYPE_CHECKING:  #162 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #162 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #162 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #162 (line in Coconut source)
        if not _coconut_match_check_4:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #165 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                example = _coconut_sentinel  #165 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #165 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_38  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                    _coconut_match_check_4 = True  #165 (line in Coconut source)
            if _coconut_match_check_4:  #165 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #165 (line in Coconut source)
                    example = _coconut_match_set_name_example  #165 (line in Coconut source)
            if _coconut_match_check_4 and not ((hasattr)(example, "__empty__")):  #165 (line in Coconut source)
                _coconut_match_check_4 = False  #165 (line in Coconut source)

            if _coconut_match_check_4:  #165 (line in Coconut source)

                    if TYPE_CHECKING:  #165 (line in Coconut source)
                        assert (hasattr)(example, "__empty__")  #165 (line in Coconut source)
                    return _coconut_tail_call_of(example.__empty__)()  #165 (line in Coconut source)

        if not _coconut_match_check_4:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #166 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #166 (line in Coconut source)
                example = _coconut_sentinel  #166 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #166 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_39):  #166 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_39  #166 (line in Coconut source)
                    if not _coconut_match_kwargs:  #166 (line in Coconut source)
                        _coconut_match_check_4 = True  #166 (line in Coconut source)
            if _coconut_match_check_4:  #166 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #166 (line in Coconut source)
                    example = _coconut_match_set_name_example  #166 (line in Coconut source)

            if _coconut_match_check_4:  #166 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(example, ())  #166 (line in Coconut source)

        if not _coconut_match_check_4:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #167 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #167 (line in Coconut source)
                example = _coconut_sentinel  #167 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #167 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_40  #167 (line in Coconut source)
                if not _coconut_match_kwargs:  #167 (line in Coconut source)
                    _coconut_match_check_4 = True  #167 (line in Coconut source)
            if _coconut_match_check_4:  #167 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #167 (line in Coconut source)
                    example = _coconut_match_set_name_example  #167 (line in Coconut source)

            if _coconut_match_check_4:  #167 (line in Coconut source)

                    return _coconut_tail_call_of(_no_instance)("Alternative", example)  #167 (line in Coconut source)



        if _coconut_match_check_4 is False:  #162 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def empty_as:', _coconut_match_args)  #162 (line in Coconut source)




class Pure(_coconut.collections.namedtuple("Pure", ('val',)), Polymorphic):  #170 (line in Coconut source)
    """
    pure(x) before it knows what Applicative it's in;
    resolved using the __pure__ method (see asTypeOf)
    """  #174 (line in Coconut source)

    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('val',)  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (val,) = _coconut.data_field_getters(1)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)

    @_coconut_tco  #176 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #176 (line in Coconut source)
        return _coconut_tail_call_of(pure_as)(self.val, example)  #177 (line in Coconut source)


    @_coconut_tco  #179 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #179 (line in Coconut source)
        return _coconut_tail_call_of(Pure)(func(self.val))  #180 (line in Coconut source)


    @_coconut_tco  #182 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #182 (line in Coconut source)
        return _coconut_tail_call_of(func)(self.val)  #183 (line in Coconut source)


    def __call__(self, *args: T.Any, **kwargs: T.Any) -> T.Any:  #185 (line in Coconut source)
        """pure in the function (reader) Applicative ignores its argument"""  #186 (line in Coconut source)
        return self.val  #187 (line in Coconut source)


    def __repr__(self) -> str:  #189 (line in Coconut source)
        return "pure(" + repr(self.val) + ")"  #190 (line in Coconut source)



class Fail(_coconut.collections.namedtuple("Fail", ('msg',)), Polymorphic):  #193 (line in Coconut source)
    """
    fail(msg) before it knows what MonadFail it's in;
    resolved using the __fail__ method (see asTypeOf)
    """  #197 (line in Coconut source)

    __slots__ = ()  #193 (line in Coconut source)
    _coconut_is_data = True  #193 (line in Coconut source)
    __match_args__ = ('msg',)  #193 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #193 (line in Coconut source)
    def __eq__(self, other):  #193 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #193 (line in Coconut source)
    def __hash__(self):  #193 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #193 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #193 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #193 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #193 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #193 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #193 (line in Coconut source)

    @_coconut_tco  #199 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #199 (line in Coconut source)
        return _coconut_tail_call_of(fail_as)(self.msg, example)  #200 (line in Coconut source)


    def __bool__(self) -> bool:  #202 (line in Coconut source)
        return False  #202 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #204 (line in Coconut source)
        return self  #204 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #206 (line in Coconut source)
        return self  #206 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #208 (line in Coconut source)
        return ()  #208 (line in Coconut source)


    def __repr__(self) -> str:  #210 (line in Coconut source)
        return "fail(" + repr(self.msg) + ")"  #211 (line in Coconut source)



class Deferred(_coconut.collections.namedtuple("Deferred", ('inner', 'op')), Polymorphic):  #214 (line in Coconut source)
    """
    The result of fmap or bind on a placeholder that can't be applied until
    the placeholder's type is known (like lift(m) or liftIO(io)); resolving
    it resolves inner and then applies op.
    """  #219 (line in Coconut source)

    __slots__ = ()  #214 (line in Coconut source)
    _coconut_is_data = True  #214 (line in Coconut source)
    __match_args__ = ('inner', 'op')  #214 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #214 (line in Coconut source)
    def __eq__(self, other):  #214 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #214 (line in Coconut source)
    def __hash__(self):  #214 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #214 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #214 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #214 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, op,) = _coconut.data_field_getters(2)  #214 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #214 (line in Coconut source)

    @_coconut_tco  #221 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #221 (line in Coconut source)
        return _coconut_tail_call_of(self.op)((asTypeOf)(self.inner, example))  #222 (line in Coconut source)


    @_coconut_tco  #224 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #224 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_partial(fmap, func))  #225 (line in Coconut source)


    @_coconut_tco  #227 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #227 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #228 (line in Coconut source)


    def __repr__(self) -> str:  #230 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #230 (line in Coconut source)



class Lift(_coconut.collections.namedtuple("Lift", ('m',)), Polymorphic):  #233 (line in Coconut source)
    """
    lift(m) before it knows what monad transformer it's lifting into;
    resolved using the __lift__ method (see asTypeOf)
    """  #237 (line in Coconut source)

    __slots__ = ()  #233 (line in Coconut source)
    _coconut_is_data = True  #233 (line in Coconut source)
    __match_args__ = ('m',)  #233 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #233 (line in Coconut source)
    def __eq__(self, other):  #233 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #233 (line in Coconut source)
    def __hash__(self):  #233 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #233 (line in Coconut source)
    if not TYPE_CHECKING:  #233 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #233 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #233 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #233 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #233 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #233 (line in Coconut source)

    @_coconut_tco  #239 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #239 (line in Coconut source)
        if (hasattr)(example, "__lift__"):  #240 (line in Coconut source)
            return _coconut_tail_call_of(example.__lift__)(self.m)  #240 (line in Coconut source)
        return _coconut_tail_call_of(_no_instance)("MonadTrans", example)  #240 (line in Coconut source)


    @_coconut_tco  #242 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #242 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_partial(fmap, func))  #243 (line in Coconut source)


    @_coconut_tco  #245 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #245 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #246 (line in Coconut source)


    def __repr__(self) -> str:  #248 (line in Coconut source)
        return "lift(" + repr(self.m) + ")"  #248 (line in Coconut source)



class LiftIO(_coconut.collections.namedtuple("LiftIO", ('io',)), Polymorphic):  #251 (line in Coconut source)
    """
    liftIO(io) before it knows what monad it's lifting into;
    resolved using the __liftIO__ method (see asTypeOf)
    """  #255 (line in Coconut source)

    __slots__ = ()  #251 (line in Coconut source)
    _coconut_is_data = True  #251 (line in Coconut source)
    __match_args__ = ('io',)  #251 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #251 (line in Coconut source)
    def __eq__(self, other):  #251 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #251 (line in Coconut source)
    def __hash__(self):  #251 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #251 (line in Coconut source)
    if not TYPE_CHECKING:  #251 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #251 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #251 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #251 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (io,) = _coconut.data_field_getters(1)  #251 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #251 (line in Coconut source)

    @_coconut_tco  #257 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #257 (line in Coconut source)
        if (hasattr)(example, "__liftIO__"):  #258 (line in Coconut source)
            return _coconut_tail_call_of(example.__liftIO__)(self.io)  #258 (line in Coconut source)
        return _coconut_tail_call_of(_no_instance)("MonadIO", example)  #258 (line in Coconut source)


    @_coconut_tco  #260 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #260 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_partial(fmap, func))  #261 (line in Coconut source)


    @_coconut_tco  #263 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #263 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #264 (line in Coconut source)


    def __repr__(self) -> str:  #266 (line in Coconut source)
        return "liftIO(" + repr(self.io) + ")"  #266 (line in Coconut source)



@_coconut_tco  #269 (line in Coconut source)
def lift(m: T.Any) -> T.Any:  #269 (line in Coconut source)
    """
    lift :: (MonadTrans t, Monad m) => m a -> t m a
    -- lift is overridden by the static __lift__ method of monad transformers
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(Lift)(m)  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift)  #269 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def liftIO(io: T.Any) -> T.Any:  #277 (line in Coconut source)
    """
    liftIO :: MonadIO m => IO a -> m a
    -- liftIO is overridden by the static __liftIO__ method (which IO and
    --  the monad transformers define)
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(LiftIO)(io)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIO)  #277 (line in Coconut source)


class Mempty(_coconut.collections.namedtuple("Mempty", ()), Polymorphic):  #286 (line in Coconut source)
    """
    mempty before it knows what Monoid it's in;
    resolved using the __mempty__ method (see asTypeOf)
    """  #290 (line in Coconut source)

    __slots__ = ()  #286 (line in Coconut source)
    _coconut_is_data = True  #286 (line in Coconut source)
    __match_args__ = ()  #286 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #286 (line in Coconut source)
    def __eq__(self, other):  #286 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #286 (line in Coconut source)
    def __hash__(self):  #286 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #286 (line in Coconut source)
    if not TYPE_CHECKING:  #286 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #286 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #286 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #286 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #286 (line in Coconut source)

    @_coconut_tco  #292 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #292 (line in Coconut source)
        return _coconut_tail_call_of(mempty_as)(example)  #293 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> T.Any:  #295 (line in Coconut source)
        return other  #295 (line in Coconut source)


    def __repr__(self) -> str:  #297 (line in Coconut source)
        return "mempty"  #297 (line in Coconut source)



class Empty(_coconut.collections.namedtuple("Empty", ()), Polymorphic):  #300 (line in Coconut source)
    """
    empty before it knows what Alternative it's in;
    resolved using the __empty__ method (see asTypeOf)
    """  #304 (line in Coconut source)

    __slots__ = ()  #300 (line in Coconut source)
    _coconut_is_data = True  #300 (line in Coconut source)
    __match_args__ = ()  #300 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #300 (line in Coconut source)
    def __eq__(self, other):  #300 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #300 (line in Coconut source)
    def __hash__(self):  #300 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #300 (line in Coconut source)
    if not TYPE_CHECKING:  #300 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #300 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #300 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #300 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #300 (line in Coconut source)

    @_coconut_tco  #306 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #306 (line in Coconut source)
        return _coconut_tail_call_of(empty_as)(example)  #307 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #309 (line in Coconut source)
        return self  #309 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #311 (line in Coconut source)
        return self  #311 (line in Coconut source)


    def __alt__(self, other: T.Any) -> T.Any:  #313 (line in Coconut source)
        return other  #313 (line in Coconut source)


    def __repr__(self) -> str:  #315 (line in Coconut source)
        return "empty"  #315 (line in Coconut source)


#: mempty :: Monoid a => a

mempty: T.Any = Mempty()  #319 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #319 (line in Coconut source)

#: empty :: Alternative f => f a
empty: T.Any = Empty()  #322 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #322 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def pure(x: T.Any) -> T.Any:  #325 (line in Coconut source)
    """
    pure :: Applicative f => a -> f a
    -- pure is overridden by the __pure__ method;
    --  until it meets a value of a concrete Applicative,
    --  pure(x) is a placeholder that acts like any Applicative
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(Pure)(x)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure)  #325 (line in Coconut source)


return_ = pure  #335 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def fail(msg: str) -> T.Any:  #338 (line in Coconut source)
    """
    fail :: MonadFail m => String -> m a
    -- fail is overridden by the __fail__ method
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(Fail)(msg)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail)  #338 (line in Coconut source)


_RESOLUTION_LIMIT = 8  #346 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def _resolve(x: T.Any, y: T.Any, depth: int=0) -> T.Any:  #349 (line in Coconut source)
    while True:  #349 (line in Coconut source)
        if depth < _RESOLUTION_LIMIT and (isinstance)(x, Polymorphic) and not (isinstance)(y, Polymorphic):  #350 (line in Coconut source)
            try:  #351 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #351 (line in Coconut source)
            except _coconut.NameError:  #351 (line in Coconut source)
                _coconut_tre_check_0 = False  #351 (line in Coconut source)
            if _coconut_tre_check_0:  #351 (line in Coconut source)
                (x, y, depth,) = (x.resolve_as(y), y, depth + 1,)  #351 (line in Coconut source)
                continue  #351 (line in Coconut source)
            else:  #351 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.resolve_as(y), y, depth + 1)  #351 (line in Coconut source)

        return x  #352 (line in Coconut source)
        return None  #349 (line in Coconut source)


_coconut_recursive_func_0 = _resolve  #349 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve)  #349 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #355 (line in Coconut source)

@_coconut_tco  #355 (line in Coconut source)
def asTypeOf(x: _coconut_typevar_A_0, y: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #355 (line in Coconut source)
    """
    asTypeOf :: a -> a -> a
    -- asTypeOf(x, y) is x, but with the placeholders pure(...), fail(...),
    --  mempty, and empty resolved to the type of y
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(_resolve)(x, y)  #361 (line in Coconut source)


# Functor:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTypeOf)  #355 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #367 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #367 (line in Coconut source)
class SupportsFmap(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #367 (line in Coconut source)
    """Anything with an __fmap__ method."""  #368 (line in Coconut source)
    def __fmap__(self, func: _coconut_typevar_F_0, /) -> _coconut_typevar_R_0:  #369 (line in Coconut source)
        return bot  #369 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #369 (line in Coconut source)

if TYPE_CHECKING:  #372 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #372 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #372 (line in Coconut source)
    _coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #372 (line in Coconut source)
    _coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #372 (line in Coconut source)
    @_coconut.typing.overload  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    def fmap(func: _coconut_typevar_F_1, obj: SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #372 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #372 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #372 (line in Coconut source)
    @_coconut.typing.overload  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], obj: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> _coconut.typing.Sequence[_coconut_typevar_B_0]:  #372 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #372 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #372 (line in Coconut source)
    @_coconut.typing.overload  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[str], str], obj: str) -> str:  #372 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #372 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #372 (line in Coconut source)
    @_coconut.typing.overload  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], obj: T.Tuple[_coconut_typevar_A_1, ...]) -> T.Tuple[_coconut_typevar_B_0, ...]:  #372 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #372 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #372 (line in Coconut source)
    @_coconut.typing.overload  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], obj: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #372 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #372 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #372 (line in Coconut source)
    @_coconut.typing.overload  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], obj: _coconut.typing.Callable[..., _coconut_typevar_A_1]) -> _coconut.typing.Callable[..., _coconut_typevar_B_0]:  #372 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #372 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #372 (line in Coconut source)
    @_coconut.typing.overload  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    def fmap(func: T.Any, obj: T.Any) -> T.Any:  #372 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #372 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    def fmap(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #372 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #372 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #372 (line in Coconut source)
else:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    @_coconut_mark_as_match  #377 (line in Coconut source)
    def fmap(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #372 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #372 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #372 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #372 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #372 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #372 (line in Coconut source)
        if TYPE_CHECKING:  #372 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #372 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #372 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #372 (line in Coconut source)
        if not _coconut_match_check_5:  #385 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #385 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #385 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #385 (line in Coconut source)
            if TYPE_CHECKING:  #385 (line in Coconut source)
                func = _coconut_sentinel  #385 (line in Coconut source)
                obj = _coconut_sentinel  #385 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #385 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #385 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #385 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_42):  #385 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_41  #385 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_42  #385 (line in Coconut source)
                    if not _coconut_match_kwargs:  #385 (line in Coconut source)
                        _coconut_match_check_5 = True  #385 (line in Coconut source)
            if _coconut_match_check_5:  #385 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #385 (line in Coconut source)
                    func = _coconut_match_set_name_func  #385 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #385 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #385 (line in Coconut source)
            if _coconut_match_check_5 and not (not (hasattr)(obj, "__fmap__")):  #385 (line in Coconut source)
                _coconut_match_check_5 = False  #385 (line in Coconut source)
# (a String is a list of Chars, so this gives back a str only for Char results,
            if _coconut_match_check_5:  #385 (line in Coconut source)

                    if TYPE_CHECKING:  #385 (line in Coconut source)
                        assert not (hasattr)(obj, "__fmap__")  #385 (line in Coconut source)
                    return _coconut_forward_compose(obj, func)  #385 (line in Coconut source)

#  where Coconut's fmap would join longer strs or raise on anything else)

        if not _coconut_match_check_5:  #388 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #388 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #388 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #388 (line in Coconut source)
            if TYPE_CHECKING:  #388 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #388 (line in Coconut source)
                func = _coconut_sentinel  #388 (line in Coconut source)
                obj = _coconut_sentinel  #388 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #388 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #388 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #388 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_44, (str, bytes, bytearray)):  #388 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_43  #388 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_44  #388 (line in Coconut source)
                    if not _coconut_match_kwargs:  #388 (line in Coconut source)
                        _coconut_match_check_5 = True  #388 (line in Coconut source)
            if _coconut_match_check_5:  #388 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #388 (line in Coconut source)
                    func = _coconut_match_set_name_func  #388 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #388 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #388 (line in Coconut source)
# (Coconut's fmap maps a Mapping's items and rebuilds it; Haskell's maps its values)
            if _coconut_match_check_5:  #388 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(obj, map(func, obj))  #388 (line in Coconut source)


        if not _coconut_match_check_5:  #390 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #390 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #390 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #390 (line in Coconut source)
            if TYPE_CHECKING:  #390 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #390 (line in Coconut source)
                func = _coconut_sentinel  #390 (line in Coconut source)
                obj = _coconut_sentinel  #390 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #390 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #390 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #390 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_46, _Mapping):  #390 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_45  #390 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_46  #390 (line in Coconut source)
                    if not _coconut_match_kwargs:  #390 (line in Coconut source)
                        _coconut_match_check_5 = True  #390 (line in Coconut source)
            if _coconut_match_check_5:  #390 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #390 (line in Coconut source)
                    func = _coconut_match_set_name_func  #390 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #390 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #390 (line in Coconut source)
            if _coconut_match_check_5 and not (not (hasattr)(obj, "__fmap__")):  #390 (line in Coconut source)
                _coconut_match_check_5 = False  #390 (line in Coconut source)

            if _coconut_match_check_5:  #390 (line in Coconut source)

                    if TYPE_CHECKING:  #390 (line in Coconut source)
                        assert not (hasattr)(obj, "__fmap__")  #390 (line in Coconut source)
                    if TYPE_CHECKING:  #391 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #391 (line in Coconut source)
                    else:  #391 (line in Coconut source)
                        @_coconut_mark_as_match  #391 (line in Coconut source)
                        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #391 (line in Coconut source)
                            _coconut_match_check_6 = False  #391 (line in Coconut source)
                            _coconut_match_temp_47 = False  #391 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_sentinel  #391 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_sentinel  #391 (line in Coconut source)
                            if TYPE_CHECKING:  #391 (line in Coconut source)
                                k = _coconut_sentinel  #391 (line in Coconut source)
                                v = _coconut_sentinel  #391 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #391 (line in Coconut source)
                            if _coconut_match_first_arg is not _coconut_sentinel:  #391 (line in Coconut source)
                                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #391 (line in Coconut source)
                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #391 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #391 (line in Coconut source)
                                _coconut_match_temp_48 = _coconut_match_args[0]  #391 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_48, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_48) == 2):  #391 (line in Coconut source)
                                    _coconut_match_temp_47 = _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)  #391 (line in Coconut source)
                                    _coconut_match_set_name_k = _coconut_match_temp_48[0]  #391 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_48[1]  #391 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #391 (line in Coconut source)
                                        _coconut_match_check_6 = True  #391 (line in Coconut source)
                            if _coconut_match_check_6:  #391 (line in Coconut source)
                                if _coconut_match_set_name_k is not _coconut_sentinel:  #391 (line in Coconut source)
                                    k = _coconut_match_set_name_k  #391 (line in Coconut source)
                                if _coconut_match_set_name_v is not _coconut_sentinel:  #391 (line in Coconut source)
                                    v = _coconut_match_set_name_v  #391 (line in Coconut source)
                            if _coconut_match_check_6 and (_coconut_match_temp_47):  #391 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, obj `isinstance` _Mapping if not obj `hasattr` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #391 (line in Coconut source)
                            if _coconut_match_check_6 is False:  #391 (line in Coconut source)
                                raise _coconut_FunctionMatchError('case(func, obj `isinstance` _Mapping if not obj `hasattr` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)', _coconut_match_args)  #391 (line in Coconut source)
                            return (k, func(v))  #391 (line in Coconut source)

                    return _coconut_tail_call_of(_builtin_fmap)((((lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), obj)  #390 (line in Coconut source)

        if not _coconut_match_check_5:  #391 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #391 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #391 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #391 (line in Coconut source)
            if TYPE_CHECKING:  #391 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #391 (line in Coconut source)
                func = _coconut_sentinel  #391 (line in Coconut source)
                obj = _coconut_sentinel  #391 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #391 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #391 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #391 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_49  #391 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_50  #391 (line in Coconut source)
                if not _coconut_match_kwargs:  #391 (line in Coconut source)
                    _coconut_match_check_5 = True  #391 (line in Coconut source)
            if _coconut_match_check_5:  #391 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #391 (line in Coconut source)
                    func = _coconut_match_set_name_func  #391 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #391 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #391 (line in Coconut source)

            if _coconut_match_check_5:  #391 (line in Coconut source)

                    return _coconut_tail_call_of(_builtin_fmap)(func, obj)  #391 (line in Coconut source)



        if _coconut_match_check_5 is False:  #372 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\fmap[A, B, R, F]:', _coconut_match_args)  #372 (line in Coconut source)




def fmapConst(x: T.Any, obj: T.Any) -> T.Any:  #394 (line in Coconut source)
    """
    fmapConst :: Functor f => a -> f b -> f a
    fmapConst = (<$)
    """  #398 (line in Coconut source)
    return fmap(const(x), obj)  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConst)  #394 (line in Coconut source)


def fmapFlipped(obj: T.Any, func: T.Any) -> T.Any:  #402 (line in Coconut source)
    """
    import Data.Functor
    fmapFlipped :: Functor f => f a -> (a -> b) -> f b
    fmapFlipped = (<&>)
    """  #407 (line in Coconut source)
    return fmap(func, obj)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapFlipped)  #402 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def fmapConstFlipped(obj: T.Any, x: T.Any) -> T.Any:  #411 (line in Coconut source)
    """
    import Data.Functor
    fmapConstFlipped :: Functor f => f a -> b -> f b
    fmapConstFlipped = ($>)
    """  #416 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)(x, obj)  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConstFlipped)  #411 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def void(obj: T.Any) -> T.Any:  #420 (line in Coconut source)
    """
    import Data.Functor
    void :: Functor f => f a -> f ()
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)((), obj)  #425 (line in Coconut source)


# Applicative:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(void)  #420 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def ap(fs: T.Any, xs: T.Any) -> T.Any:  #431 (line in Coconut source)
    """
    ap :: Applicative f => f (a -> b) -> f a -> f b
    ap = (<*>)
    -- ap is overridden by the __ap__ method;
    --  the default implementation uses bind and fmap
    """  #437 (line in Coconut source)
    resolved_fs = (asTypeOf)(fs, xs)  #438 (line in Coconut source)
    resolved_xs = (asTypeOf)(xs, resolved_fs)  #439 (line in Coconut source)
    if (hasattr)(resolved_fs, "__ap__"):  #440 (line in Coconut source)
        return _coconut_tail_call_of(resolved_fs.__ap__)(resolved_xs)  #441 (line in Coconut source)
    return _coconut_tail_call_of((bind))(resolved_fs, (lambda f: fmap(f, resolved_xs)))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap)  #431 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #445 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #445 (line in Coconut source)

def liftA(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_1], xs: T.Any) -> T.Any:  #445 (line in Coconut source)
    """
    liftA :: Applicative f => (a -> b) -> f a -> f b
    """  #448 (line in Coconut source)
    return fmap(func, xs)  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA)  #445 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #452 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #452 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #452 (line in Coconut source)

@_coconut_tco  #452 (line in Coconut source)
def liftA2(func: _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_B_2], _coconut_typevar_C_0], xs: T.Any, ys: T.Any) -> T.Any:  #452 (line in Coconut source)
    """
    liftA2 :: Applicative f => (a -> b -> c) -> f a -> f b -> f c
    -- func should be a two-argument (uncurried) function
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of((ap))(fmap(_coconut_partial(_coconut_partial, func), xs), ys)  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2)  #452 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #460 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #460 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #460 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #460 (line in Coconut source)

@_coconut_tco  #460 (line in Coconut source)
def liftA3(func: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_B_3, _coconut_typevar_C_1], _coconut_typevar_D_0], xs: T.Any, ys: T.Any, zs: T.Any) -> T.Any:  #460 (line in Coconut source)
    """
    liftA3 :: Applicative f => (a -> b -> c -> d) -> f a -> f b -> f c -> f d
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of((ap))((ap)(fmap(lambda x: lambda y: lambda z: func(x, y, z), xs), ys), zs)  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA3)  #460 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def seqAr(xs: T.Any, ys: T.Any) -> T.Any:  #467 (line in Coconut source)
    """
    seqAr :: Applicative f => f a -> f b -> f b
    seqAr = (*>)
    """  #471 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda _, y: y, xs, ys)  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAr)  #467 (line in Coconut source)


@_coconut_tco  #475 (line in Coconut source)
def seqAl(xs: T.Any, ys: T.Any) -> T.Any:  #475 (line in Coconut source)
    """
    seqAl :: Applicative f => f a -> f b -> f a
    seqAl = (<*)
    """  #479 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda x, _: x, xs, ys)  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAl)  #475 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def _apply_to(x: T.Any, f: T.Any) -> T.Any:  #483 (line in Coconut source)
    return _coconut_tail_call_of(f)(x)  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_to)  #483 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def apFlipped(xs: T.Any, fs: T.Any) -> T.Any:  #486 (line in Coconut source)
    """
    apFlipped :: Applicative f => f a -> f (a -> b) -> f b
    apFlipped = (<**>)
    """  #490 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(_apply_to, xs, fs)  #491 (line in Coconut source)


# Monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apFlipped)  #486 (line in Coconut source)


_coconut_typevar_F_2 = _coconut.typing.TypeVar("_coconut_typevar_F_2", infer_variance=True)  #497 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #497 (line in Coconut source)
class SupportsBind(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_2, _coconut_typevar_R_2]):  #497 (line in Coconut source)
    """Anything with a __bind__ method."""  #498 (line in Coconut source)
    def __bind__(self, func: _coconut_typevar_F_2, /) -> _coconut_typevar_R_2:  #499 (line in Coconut source)
        return bot  #499 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #499 (line in Coconut source)

def _flat_items(m: T.Any, func: T.Any) -> T.Iterator[T.Any]:  #502 (line in Coconut source)
    return (y for x in m for y in (_foldable_items)(((asTypeOf)(func(x), m))))  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat_items)  #502 (line in Coconut source)


@_coconut_tco  #506 (line in Coconut source)
def _foldable_items(xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #506 (line in Coconut source)
    if (hasattr)(xs, "__toList__"):  #507 (line in Coconut source)
        return _coconut_tail_call_of(xs.__toList__)()  #507 (line in Coconut source)
    return xs  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldable_items)  #506 (line in Coconut source)


def _is_polymorphic_monad(m: T.Any) -> bool:  #510 (line in Coconut source)
    return (isinstance)(m, Polymorphic) and (hasattr)(m, "__bind__")  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_polymorphic_monad)  #510 (line in Coconut source)


if TYPE_CHECKING:  #514 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #514 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #514 (line in Coconut source)
    _coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #514 (line in Coconut source)
    _coconut_typevar_F_3 = _coconut.typing.TypeVar("_coconut_typevar_F_3", infer_variance=True)  #514 (line in Coconut source)
    @_coconut.typing.overload  #514 (line in Coconut source)
    @_coconut_tco  #514 (line in Coconut source)
    def bind(m: SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], func: _coconut_typevar_F_3) -> _coconut_typevar_R_3:  #514 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #514 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #514 (line in Coconut source)
    @_coconut.typing.overload  #514 (line in Coconut source)
    @_coconut_tco  #514 (line in Coconut source)
    def bind(m: _coconut.typing.Sequence[_coconut_typevar_A_5], func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut.typing.Sequence[_coconut_typevar_B_4]]) -> _coconut.typing.Sequence[_coconut_typevar_B_4]:  #514 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #514 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #514 (line in Coconut source)
    @_coconut.typing.overload  #514 (line in Coconut source)
    @_coconut_tco  #514 (line in Coconut source)
    def bind(m: T.Tuple[_coconut_typevar_A_5, ...], func: _coconut.typing.Callable[[_coconut_typevar_A_5], T.Tuple[_coconut_typevar_B_4, ...]]) -> T.Tuple[_coconut_typevar_B_4, ...]:  #514 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #514 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #514 (line in Coconut source)
    @_coconut.typing.overload  #514 (line in Coconut source)
    @_coconut_tco  #514 (line in Coconut source)
    def bind(m: T.Any, func: T.Any) -> T.Any:  #514 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #514 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #514 (line in Coconut source)
    @_coconut_tco  #514 (line in Coconut source)
    def bind(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #514 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #514 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #514 (line in Coconut source)
else:  #514 (line in Coconut source)
    @_coconut_tco  #514 (line in Coconut source)
    @_coconut_mark_as_match  #521 (line in Coconut source)
    def bind(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #514 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #514 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #514 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #514 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #514 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #514 (line in Coconut source)
        if TYPE_CHECKING:  #514 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #514 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #514 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #514 (line in Coconut source)
        if not _coconut_match_check_7:  #526 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #526 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #526 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #526 (line in Coconut source)
            if TYPE_CHECKING:  #526 (line in Coconut source)
                m = _coconut_sentinel  #526 (line in Coconut source)
                func = _coconut_sentinel  #526 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #526 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #526 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #526 (line in Coconut source)
                if (_is_polymorphic_monad)(_coconut_match_temp_51):  #526 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_51  #526 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_52  #526 (line in Coconut source)
                    if not _coconut_match_kwargs:  #526 (line in Coconut source)
                        _coconut_match_check_7 = True  #526 (line in Coconut source)
            if _coconut_match_check_7:  #526 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #526 (line in Coconut source)
                    m = _coconut_match_set_name_m  #526 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #526 (line in Coconut source)
                    func = _coconut_match_set_name_func  #526 (line in Coconut source)
# (the other cases resolve func's placeholders, like pure(x), against m)
            if _coconut_match_check_7:  #526 (line in Coconut source)

                    return _coconut_tail_call_of(m.__bind__)(func)  #526 (line in Coconut source)


        if not _coconut_match_check_7:  #528 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #528 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #528 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #528 (line in Coconut source)
            if TYPE_CHECKING:  #528 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #528 (line in Coconut source)
                m = _coconut_sentinel  #528 (line in Coconut source)
                func = _coconut_sentinel  #528 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #528 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #528 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #528 (line in Coconut source)
                if (hasattr)(_coconut_match_temp_53, "__bind__"):  #528 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_53  #528 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_54  #528 (line in Coconut source)
                    if not _coconut_match_kwargs:  #528 (line in Coconut source)
                        _coconut_match_check_7 = True  #528 (line in Coconut source)
            if _coconut_match_check_7:  #528 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #528 (line in Coconut source)
                    m = _coconut_match_set_name_m  #528 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #528 (line in Coconut source)
                    func = _coconut_match_set_name_func  #528 (line in Coconut source)

            if _coconut_match_check_7:  #528 (line in Coconut source)

                    return _coconut_tail_call_of(m.__bind__)(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)))  #528 (line in Coconut source)

        if not _coconut_match_check_7:  #529 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #529 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #529 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #529 (line in Coconut source)
            if TYPE_CHECKING:  #529 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #529 (line in Coconut source)
                m = _coconut_sentinel  #529 (line in Coconut source)
                func = _coconut_sentinel  #529 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #529 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #529 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #529 (line in Coconut source)
                if (hasattr)(_coconut_match_temp_55, "__join__"):  #529 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_55  #529 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_56  #529 (line in Coconut source)
                    if not _coconut_match_kwargs:  #529 (line in Coconut source)
                        _coconut_match_check_7 = True  #529 (line in Coconut source)
            if _coconut_match_check_7:  #529 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #529 (line in Coconut source)
                    m = _coconut_match_set_name_m  #529 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #529 (line in Coconut source)
                    func = _coconut_match_set_name_func  #529 (line in Coconut source)

            if _coconut_match_check_7:  #529 (line in Coconut source)

                    return _coconut_tail_call_of(_builtin_fmap(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)), m).__join__)()  #529 (line in Coconut source)

        if not _coconut_match_check_7:  #530 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #530 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #530 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #530 (line in Coconut source)
            if TYPE_CHECKING:  #530 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #530 (line in Coconut source)
                m = _coconut_sentinel  #530 (line in Coconut source)
                func = _coconut_sentinel  #530 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #530 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #530 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #530 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_57):  #530 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_57  #530 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_58  #530 (line in Coconut source)
                    if not _coconut_match_kwargs:  #530 (line in Coconut source)
                        _coconut_match_check_7 = True  #530 (line in Coconut source)
            if _coconut_match_check_7:  #530 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #530 (line in Coconut source)
                    m = _coconut_match_set_name_m  #530 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #530 (line in Coconut source)
                    func = _coconut_match_set_name_func  #530 (line in Coconut source)

            if _coconut_match_check_7:  #530 (line in Coconut source)

                    return _coconut_tail_call_of(m.and_then)(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)))  #530 (line in Coconut source)

        if not _coconut_match_check_7:  #531 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #531 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #531 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #531 (line in Coconut source)
            if TYPE_CHECKING:  #531 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #531 (line in Coconut source)
                m = _coconut_sentinel  #531 (line in Coconut source)
                func = _coconut_sentinel  #531 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #531 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #531 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #531 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_59):  #531 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_59  #531 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_60  #531 (line in Coconut source)
                    if not _coconut_match_kwargs:  #531 (line in Coconut source)
                        _coconut_match_check_7 = True  #531 (line in Coconut source)
            if _coconut_match_check_7:  #531 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #531 (line in Coconut source)
                    m = _coconut_match_set_name_m  #531 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #531 (line in Coconut source)
                    func = _coconut_match_set_name_func  #531 (line in Coconut source)

            if _coconut_match_check_7:  #531 (line in Coconut source)

                    return lambda r: func(m(r))(r)  #531 (line in Coconut source)

        if not _coconut_match_check_7:  #532 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #532 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #532 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #532 (line in Coconut source)
            if TYPE_CHECKING:  #532 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #532 (line in Coconut source)
                m = _coconut_sentinel  #532 (line in Coconut source)
                func = _coconut_sentinel  #532 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #532 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #532 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #532 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_61, _Iterator):  #532 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_61  #532 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_62  #532 (line in Coconut source)
                    if not _coconut_match_kwargs:  #532 (line in Coconut source)
                        _coconut_match_check_7 = True  #532 (line in Coconut source)
            if _coconut_match_check_7:  #532 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #532 (line in Coconut source)
                    m = _coconut_match_set_name_m  #532 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #532 (line in Coconut source)
                    func = _coconut_match_set_name_func  #532 (line in Coconut source)

            if _coconut_match_check_7:  #532 (line in Coconut source)

                    return _coconut_tail_call_of(_flat_items)(m, func)  #532 (line in Coconut source)

        if not _coconut_match_check_7:  #533 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #533 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #533 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #533 (line in Coconut source)
            if TYPE_CHECKING:  #533 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #533 (line in Coconut source)
                m = _coconut_sentinel  #533 (line in Coconut source)
                func = _coconut_sentinel  #533 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #533 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #533 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #533 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_63, _Iterable):  #533 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_63  #533 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_64  #533 (line in Coconut source)
                    if not _coconut_match_kwargs:  #533 (line in Coconut source)
                        _coconut_match_check_7 = True  #533 (line in Coconut source)
            if _coconut_match_check_7:  #533 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #533 (line in Coconut source)
                    m = _coconut_match_set_name_m  #533 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #533 (line in Coconut source)
                    func = _coconut_match_set_name_func  #533 (line in Coconut source)

            if _coconut_match_check_7:  #533 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(m, _flat_items(m, func))  #533 (line in Coconut source)

        if not _coconut_match_check_7:  #534 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #534 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #534 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #534 (line in Coconut source)
            if TYPE_CHECKING:  #534 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #534 (line in Coconut source)
                m = _coconut_sentinel  #534 (line in Coconut source)
                func = _coconut_sentinel  #534 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #534 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #534 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #534 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_65  #534 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_66  #534 (line in Coconut source)
                if not _coconut_match_kwargs:  #534 (line in Coconut source)
                    _coconut_match_check_7 = True  #534 (line in Coconut source)
            if _coconut_match_check_7:  #534 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #534 (line in Coconut source)
                    m = _coconut_match_set_name_m  #534 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #534 (line in Coconut source)
                    func = _coconut_match_set_name_func  #534 (line in Coconut source)

            if _coconut_match_check_7:  #534 (line in Coconut source)

                    return _coconut_tail_call_of(_no_instance)("Monad", m)  #534 (line in Coconut source)



        if _coconut_match_check_7 is False:  #514 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bind[A, B, R, F]:', _coconut_match_args)  #514 (line in Coconut source)




@_coconut_tco  #537 (line in Coconut source)
def bindFrom(func: T.Any, m: T.Any) -> T.Any:  #537 (line in Coconut source)
    """
    bindFrom :: Monad m => (a -> m b) -> m a -> m b
    bindFrom = (=<<)
    """  #541 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, func)  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindFrom)  #537 (line in Coconut source)


@_coconut_tco  #545 (line in Coconut source)
def seqM(m1: T.Any, m2: T.Any) -> T.Any:  #545 (line in Coconut source)
    """
    seqM :: Monad m => m a -> m b -> m b
    seqM = (>>)
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda _: m2))  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqM)  #545 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def join(mm: T.Any) -> T.Any:  #553 (line in Coconut source)
    """
    join :: Monad m => m (m a) -> m a
    -- join is overridden by the __join__ method, if there is one,
    --  and is otherwise bind(mm, id)
    """  #558 (line in Coconut source)
    if (hasattr)(mm, "__join__") and not (hasattr)(mm, "__bind__"):  #559 (line in Coconut source)
        return _coconut_tail_call_of(mm.__join__)()  #559 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mm, ident)  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #553 (line in Coconut source)


def kleisli(f: T.Any, g: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #562 (line in Coconut source)
    """
    kleisli :: Monad m => (a -> m b) -> (b -> m c) -> a -> m c
    kleisli = (>=>)
    """  #566 (line in Coconut source)
    return lambda *args, **kwargs: (bind)(f(*args, **kwargs), g)  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisli)  #562 (line in Coconut source)


@_coconut_tco  #570 (line in Coconut source)
def kleisliFrom(g: T.Any, f: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #570 (line in Coconut source)
    """
    kleisliFrom :: Monad m => (b -> m c) -> (a -> m b) -> a -> m c
    kleisliFrom = (<=<)
    """  #574 (line in Coconut source)
    return _coconut_tail_call_of(kleisli)(f, g)  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisliFrom)  #570 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #578 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #578 (line in Coconut source)

@_coconut_tco  #578 (line in Coconut source)
def liftM(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_B_5], m: T.Any) -> T.Any:  #578 (line in Coconut source)
    """
    liftM :: Monad m => (a1 -> r) -> m a1 -> m r
    """  #581 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda x: pure(func(x))))  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM)  #578 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #585 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #585 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #585 (line in Coconut source)

@_coconut_tco  #585 (line in Coconut source)
def liftM2(func: _coconut.typing.Callable[[_coconut_typevar_A_7, _coconut_typevar_B_6], _coconut_typevar_C_2], m1: T.Any, m2: T.Any) -> T.Any:  #585 (line in Coconut source)
    """
    liftM2 :: Monad m => (a1 -> a2 -> r) -> m a1 -> m a2 -> m r
    """  #588 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda x: (bind)(m2, (lambda y: pure(func(x, y))))))  #589 (line in Coconut source)


# Semigroup and Monoid:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM2)  #585 (line in Coconut source)


if TYPE_CHECKING:  #595 (line in Coconut source)
    @_coconut_tco  #595 (line in Coconut source)
    def _mappend(x: T.Any, y: T.Any) -> T.Any:  #595 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #595 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #595 (line in Coconut source)
else:  #595 (line in Coconut source)
    @_coconut_tco  #595 (line in Coconut source)
    @_coconut_mark_as_match  #596 (line in Coconut source)
    def _mappend(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #595 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #595 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #595 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #595 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #595 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #595 (line in Coconut source)
        if TYPE_CHECKING:  #595 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #595 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #595 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #595 (line in Coconut source)
        if not _coconut_match_check_8:  #598 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #598 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #598 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #598 (line in Coconut source)
            if TYPE_CHECKING:  #598 (line in Coconut source)
                x = _coconut_sentinel  #598 (line in Coconut source)
                y = _coconut_sentinel  #598 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #598 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #598 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #598 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_67  #598 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_68  #598 (line in Coconut source)
                if not _coconut_match_kwargs:  #598 (line in Coconut source)
                    _coconut_match_check_8 = True  #598 (line in Coconut source)
            if _coconut_match_check_8:  #598 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #598 (line in Coconut source)
                    x = _coconut_match_set_name_x  #598 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #598 (line in Coconut source)
                    y = _coconut_match_set_name_y  #598 (line in Coconut source)
            if _coconut_match_check_8 and not ((hasattr)(x, "__mappend__")):  #598 (line in Coconut source)
                _coconut_match_check_8 = False  #598 (line in Coconut source)

            if _coconut_match_check_8:  #598 (line in Coconut source)

                    if TYPE_CHECKING:  #598 (line in Coconut source)
                        assert (hasattr)(x, "__mappend__")  #598 (line in Coconut source)
                    return _coconut_tail_call_of(x.__mappend__)(y)  #598 (line in Coconut source)

        if not _coconut_match_check_8:  #599 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #599 (line in Coconut source)
            if TYPE_CHECKING:  #599 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #599 (line in Coconut source)
            if _coconut_match_args_len == 2:  #599 (line in Coconut source)
                if _coconut_match_args[0] is None:  #599 (line in Coconut source)
                    if not _coconut_match_kwargs:  #599 (line in Coconut source)
                        _coconut_match_check_8 = True  #599 (line in Coconut source)

            if _coconut_match_check_8:  #599 (line in Coconut source)

                    return None  #599 (line in Coconut source)

        if not _coconut_match_check_8:  #600 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #600 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #600 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #600 (line in Coconut source)
            if TYPE_CHECKING:  #600 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #600 (line in Coconut source)
                x = _coconut_sentinel  #600 (line in Coconut source)
                y = _coconut_sentinel  #600 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #600 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #600 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #600 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_69):  #600 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_69  #600 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_70  #600 (line in Coconut source)
                    if not _coconut_match_kwargs:  #600 (line in Coconut source)
                        _coconut_match_check_8 = True  #600 (line in Coconut source)
            if _coconut_match_check_8:  #600 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #600 (line in Coconut source)
                    x = _coconut_match_set_name_x  #600 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #600 (line in Coconut source)
                    y = _coconut_match_set_name_y  #600 (line in Coconut source)
            if _coconut_match_check_8 and not (len(x) == len(y)):  #600 (line in Coconut source)
                _coconut_match_check_8 = False  #600 (line in Coconut source)

            if _coconut_match_check_8:  #600 (line in Coconut source)

                    if TYPE_CHECKING:  #600 (line in Coconut source)
                        assert len(x) == len(y)  #600 (line in Coconut source)
                    return tuple((mappend(a, b) for a, b in zip(x, y)))  #600 (line in Coconut source)

        if not _coconut_match_check_8:  #601 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #601 (line in Coconut source)
            if TYPE_CHECKING:  #601 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #601 (line in Coconut source)
            if _coconut_match_args_len == 2:  #601 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_args[0]):  #601 (line in Coconut source)
                    if not _coconut_match_kwargs:  #601 (line in Coconut source)
                        _coconut_match_check_8 = True  #601 (line in Coconut source)

            if _coconut_match_check_8:  #601 (line in Coconut source)

                    raise TypeError("mappend: tuples must have the same length")  #602 (line in Coconut source)

        if not _coconut_match_check_8:  #603 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #603 (line in Coconut source)
            if TYPE_CHECKING:  #603 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #603 (line in Coconut source)
            if _coconut_match_args_len == 2:  #603 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (bool, int, float, complex)):  #603 (line in Coconut source)
                    if not _coconut_match_kwargs:  #603 (line in Coconut source)
                        _coconut_match_check_8 = True  #603 (line in Coconut source)

            if _coconut_match_check_8:  #603 (line in Coconut source)

                    raise TypeError("numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #604 (line in Coconut source)

        if not _coconut_match_check_8:  #607 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #607 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #607 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #607 (line in Coconut source)
            if TYPE_CHECKING:  #607 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #607 (line in Coconut source)
                x = _coconut_sentinel  #607 (line in Coconut source)
                y = _coconut_sentinel  #607 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #607 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #607 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #607 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_71, (str, bytes, list)):  #607 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_71  #607 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_72  #607 (line in Coconut source)
                    if not _coconut_match_kwargs:  #607 (line in Coconut source)
                        _coconut_match_check_8 = True  #607 (line in Coconut source)
            if _coconut_match_check_8:  #607 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #607 (line in Coconut source)
                    x = _coconut_match_set_name_x  #607 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #607 (line in Coconut source)
                    y = _coconut_match_set_name_y  #607 (line in Coconut source)

            if _coconut_match_check_8:  #607 (line in Coconut source)

                    return x + y  #607 (line in Coconut source)

        if not _coconut_match_check_8:  #608 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #608 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #608 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #608 (line in Coconut source)
            if TYPE_CHECKING:  #608 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #608 (line in Coconut source)
                x = _coconut_sentinel  #608 (line in Coconut source)
                y = _coconut_sentinel  #608 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #608 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #608 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #608 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_73, (set, frozenset)):  #608 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_73  #608 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_74  #608 (line in Coconut source)
                    if not _coconut_match_kwargs:  #608 (line in Coconut source)
                        _coconut_match_check_8 = True  #608 (line in Coconut source)
            if _coconut_match_check_8:  #608 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #608 (line in Coconut source)
                    x = _coconut_match_set_name_x  #608 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #608 (line in Coconut source)
                    y = _coconut_match_set_name_y  #608 (line in Coconut source)

            if _coconut_match_check_8:  #608 (line in Coconut source)

                    return x | y  #608 (line in Coconut source)

        if not _coconut_match_check_8:  #609 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #609 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #609 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #609 (line in Coconut source)
            if TYPE_CHECKING:  #609 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #609 (line in Coconut source)
                x = _coconut_sentinel  #609 (line in Coconut source)
                y = _coconut_sentinel  #609 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #609 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #609 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #609 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_75, _Mapping):  #609 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_75  #609 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_76  #609 (line in Coconut source)
                    if not _coconut_match_kwargs:  #609 (line in Coconut source)
                        _coconut_match_check_8 = True  #609 (line in Coconut source)
            if _coconut_match_check_8:  #609 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #609 (line in Coconut source)
                    x = _coconut_match_set_name_x  #609 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #609 (line in Coconut source)
                    y = _coconut_match_set_name_y  #609 (line in Coconut source)

            if _coconut_match_check_8:  #609 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(x, (flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: y.items(), lambda: x.items()))))  #609 (line in Coconut source)

        if not _coconut_match_check_8:  #610 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #610 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #610 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #610 (line in Coconut source)
            if TYPE_CHECKING:  #610 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #610 (line in Coconut source)
                f = _coconut_sentinel  #610 (line in Coconut source)
                g = _coconut_sentinel  #610 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #610 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #610 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #610 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_77):  #610 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_77  #610 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_78  #610 (line in Coconut source)
                    if not _coconut_match_kwargs:  #610 (line in Coconut source)
                        _coconut_match_check_8 = True  #610 (line in Coconut source)
            if _coconut_match_check_8:  #610 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #610 (line in Coconut source)
                    f = _coconut_match_set_name_f  #610 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #610 (line in Coconut source)
                    g = _coconut_match_set_name_g  #610 (line in Coconut source)

            if _coconut_match_check_8:  #610 (line in Coconut source)

                    return lambda *args, **kwargs: mappend(f(*args, **kwargs), g(*args, **kwargs))  #610 (line in Coconut source)

        if not _coconut_match_check_8:  #611 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #611 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #611 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #611 (line in Coconut source)
            if TYPE_CHECKING:  #611 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #611 (line in Coconut source)
                x = _coconut_sentinel  #611 (line in Coconut source)
                y = _coconut_sentinel  #611 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #611 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #611 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #611 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_79, _Iterator):  #611 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_79  #611 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_80  #611 (line in Coconut source)
                    if not _coconut_match_kwargs:  #611 (line in Coconut source)
                        _coconut_match_check_8 = True  #611 (line in Coconut source)
            if _coconut_match_check_8:  #611 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #611 (line in Coconut source)
                    x = _coconut_match_set_name_x  #611 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #611 (line in Coconut source)
                    y = _coconut_match_set_name_y  #611 (line in Coconut source)

            if _coconut_match_check_8:  #611 (line in Coconut source)

                    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #611 (line in Coconut source)

        if not _coconut_match_check_8:  #612 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #612 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #612 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #612 (line in Coconut source)
            if TYPE_CHECKING:  #612 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #612 (line in Coconut source)
                x = _coconut_sentinel  #612 (line in Coconut source)
                y = _coconut_sentinel  #612 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #612 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #612 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #612 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_81, _Iterable):  #612 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_81  #612 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_82  #612 (line in Coconut source)
                    if not _coconut_match_kwargs:  #612 (line in Coconut source)
                        _coconut_match_check_8 = True  #612 (line in Coconut source)
            if _coconut_match_check_8:  #612 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #612 (line in Coconut source)
                    x = _coconut_match_set_name_x  #612 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #612 (line in Coconut source)
                    y = _coconut_match_set_name_y  #612 (line in Coconut source)

            if _coconut_match_check_8:  #612 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #612 (line in Coconut source)

        if not _coconut_match_check_8:  #613 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #613 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #613 (line in Coconut source)
            if TYPE_CHECKING:  #613 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #613 (line in Coconut source)
                x = _coconut_sentinel  #613 (line in Coconut source)
            if (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #613 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #613 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_83  #613 (line in Coconut source)
                if not _coconut_match_kwargs:  #613 (line in Coconut source)
                    _coconut_match_check_8 = True  #613 (line in Coconut source)
            if _coconut_match_check_8:  #613 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #613 (line in Coconut source)
                    x = _coconut_match_set_name_x  #613 (line in Coconut source)

            if _coconut_match_check_8:  #613 (line in Coconut source)

                    return _coconut_tail_call_of(_no_instance)("Semigroup", x)  #613 (line in Coconut source)



        if _coconut_match_check_8 is False:  #595 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mappend:', _coconut_match_args)  #595 (line in Coconut source)




if TYPE_CHECKING:  #616 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #616 (line in Coconut source)
    def mappend(x: _coconut_typevar_A_8, y: _coconut_typevar_A_8) -> _coconut_typevar_A_8:  #616 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #616 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #616 (line in Coconut source)
else:  #616 (line in Coconut source)
    @_coconut_mark_as_match  #616 (line in Coconut source)
    def mappend(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #616 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #616 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #616 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #616 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #616 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #616 (line in Coconut source)
        if TYPE_CHECKING:  #616 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #616 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #616 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #616 (line in Coconut source)
        if not _coconut_match_check_9:  #626 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #626 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #626 (line in Coconut source)
            if TYPE_CHECKING:  #626 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_sentinel  #626 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_sentinel  #626 (line in Coconut source)
                y = _coconut_sentinel  #626 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #626 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[0]  #626 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #626 (line in Coconut source)
                _coconut_match_temp_87 = Mempty  #626 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_86  #626 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_84, _coconut_match_temp_87)):  #626 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut.getattr(_coconut_match_temp_87, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_87, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_87)  #626 (line in Coconut source)
                    if not _coconut_match_kwargs:  #626 (line in Coconut source)
                        _coconut_match_check_9 = True  #626 (line in Coconut source)
            if _coconut_match_check_9:  #626 (line in Coconut source)
                _coconut_match_check_9 = False  #626 (line in Coconut source)
                if not _coconut_match_check_9:  #626 (line in Coconut source)
                    if _coconut_match_temp_85:  #626 (line in Coconut source)
                        if TYPE_CHECKING:  #626 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_84, Mempty)  #626 (line in Coconut source)
                        _coconut_match_temp_88 = (_coconut_tuple_len(_coconut_match_temp_84) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_84, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_84) <= _coconut.len(_coconut.getattr(_coconut_match_temp_84, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_84, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_84, i) == _coconut.getattr(_coconut_match_temp_84, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_84, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_84, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_84) == 0  #626 (line in Coconut source)
                        if _coconut_match_temp_88:  #626 (line in Coconut source)
                            _coconut_match_check_9 = True  #626 (line in Coconut source)

                if not _coconut_match_check_9 and not TYPE_CHECKING:  #626 (line in Coconut source)
                    if not _coconut_match_temp_85:  #626 (line in Coconut source)
                        _coconut_match_temp_89 = _coconut_self_match(Mempty, _coconut_match_temp_84)  #626 (line in Coconut source)
                        _coconut_match_check_9 = True  #626 (line in Coconut source)
                    if _coconut_match_check_9:  #626 (line in Coconut source)
                        _coconut_match_check_9 = False  #626 (line in Coconut source)
                        if not _coconut_match_check_9 and not TYPE_CHECKING:  #626 (line in Coconut source)
                            if _coconut_match_temp_89:  #626 (line in Coconut source)
                                _coconut_match_check_9 = True  #626 (line in Coconut source)

                        if not _coconut_match_check_9:  #626 (line in Coconut source)
                            if not _coconut_match_temp_89:  #626 (line in Coconut source)
                                _coconut_match_check_9 = True  #626 (line in Coconut source)




            if _coconut_match_check_9:  #626 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #626 (line in Coconut source)
                    y = _coconut_match_set_name_y  #626 (line in Coconut source)

            if _coconut_match_check_9:  #626 (line in Coconut source)

                    return y  #626 (line in Coconut source)

        if not _coconut_match_check_9:  #627 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[1], Mempty)):  #627 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #627 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #627 (line in Coconut source)
                if TYPE_CHECKING:  #627 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #627 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_sentinel  #627 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_sentinel  #627 (line in Coconut source)
                    x = _coconut_sentinel  #627 (line in Coconut source)
                if (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #627 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #627 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_args[1]  #627 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_92  #627 (line in Coconut source)
                    _coconut_match_temp_93 = Mempty  #627 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_90, _coconut_match_temp_93)):  #627 (line in Coconut source)
                        _coconut_match_temp_91 = _coconut.getattr(_coconut_match_temp_93, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_93, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_93)  #627 (line in Coconut source)
                        if not _coconut_match_kwargs:  #627 (line in Coconut source)
                            _coconut_match_check_9 = True  #627 (line in Coconut source)
                if _coconut_match_check_9:  #627 (line in Coconut source)
                    _coconut_match_check_9 = False  #627 (line in Coconut source)
                    if not _coconut_match_check_9:  #627 (line in Coconut source)
                        if _coconut_match_temp_91:  #627 (line in Coconut source)
                            if TYPE_CHECKING:  #627 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_90, Mempty)  #627 (line in Coconut source)
                            _coconut_match_temp_94 = (_coconut_tuple_len(_coconut_match_temp_90) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_90, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_90) <= _coconut.len(_coconut.getattr(_coconut_match_temp_90, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_90, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_90, i) == _coconut.getattr(_coconut_match_temp_90, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_90, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_90, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_90) == 0  #627 (line in Coconut source)
                            if _coconut_match_temp_94:  #627 (line in Coconut source)
                                _coconut_match_check_9 = True  #627 (line in Coconut source)

                    if not _coconut_match_check_9 and not TYPE_CHECKING:  #627 (line in Coconut source)
                        if not _coconut_match_temp_91:  #627 (line in Coconut source)
                            _coconut_match_temp_95 = _coconut_self_match(Mempty, _coconut_match_temp_90)  #627 (line in Coconut source)
                            _coconut_match_check_9 = True  #627 (line in Coconut source)
                        if _coconut_match_check_9:  #627 (line in Coconut source)
                            _coconut_match_check_9 = False  #627 (line in Coconut source)
                            if not _coconut_match_check_9 and not TYPE_CHECKING:  #627 (line in Coconut source)
                                if _coconut_match_temp_95:  #627 (line in Coconut source)
                                    _coconut_match_check_9 = True  #627 (line in Coconut source)

                            if not _coconut_match_check_9:  #627 (line in Coconut source)
                                if not _coconut_match_temp_95:  #627 (line in Coconut source)
                                    _coconut_match_check_9 = True  #627 (line in Coconut source)




                if _coconut_match_check_9:  #627 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #627 (line in Coconut source)
                        x = _coconut_match_set_name_x  #627 (line in Coconut source)

            if _coconut_match_check_9:  #627 (line in Coconut source)

                    return x  #627 (line in Coconut source)

        if not _coconut_match_check_9:  #628 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #628 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #628 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #628 (line in Coconut source)
            if TYPE_CHECKING:  #628 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #628 (line in Coconut source)
                x = _coconut_sentinel  #628 (line in Coconut source)
                y = _coconut_sentinel  #628 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #628 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #628 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #628 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_96  #628 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_97  #628 (line in Coconut source)
                if not _coconut_match_kwargs:  #628 (line in Coconut source)
                    _coconut_match_check_9 = True  #628 (line in Coconut source)
            if _coconut_match_check_9:  #628 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #628 (line in Coconut source)
                    x = _coconut_match_set_name_x  #628 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #628 (line in Coconut source)
                    y = _coconut_match_set_name_y  #628 (line in Coconut source)

            if _coconut_match_check_9:  #628 (line in Coconut source)

                    return (lambda rx: _mappend(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #628 (line in Coconut source)



        if _coconut_match_check_9 is False:  #616 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mappend[A]:', _coconut_match_args)  #616 (line in Coconut source)




_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #631 (line in Coconut source)

@_coconut_tco  #631 (line in Coconut source)
def mconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_9]) -> _coconut_typevar_A_9:  #631 (line in Coconut source)
    """
    mconcat :: Monoid a => [a] -> a
    """  #634 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: lambda acc, x: mappend(x, acc), 2: mempty}, 3, ())))(reversed(tuple(xs)))  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #631 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #638 (line in Coconut source)

def sconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut_typevar_A_10:  #638 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #641 (line in Coconut source)
    return reduce(mappend, xs)  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #638 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #645 (line in Coconut source)

@_coconut_tco  #645 (line in Coconut source)
def stimes(n: int, x: _coconut_typevar_A_11) -> _coconut_typevar_A_11:  #645 (line in Coconut source)
    """
    stimes :: (Integral b, Semigroup a) => b -> a -> a
    """  #648 (line in Coconut source)
    if n <= 0:  #649 (line in Coconut source)
        raise ValueError("stimes: positive multiplier expected")  #650 (line in Coconut source)
    return _coconut_tail_call_of((sconcat))((x,) * n)  #651 (line in Coconut source)


# Alternative and MonadPlus:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimes)  #645 (line in Coconut source)


if TYPE_CHECKING:  #657 (line in Coconut source)
    @_coconut_tco  #657 (line in Coconut source)
    def _alt(x: T.Any, y: T.Any) -> T.Any:  #657 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #657 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #657 (line in Coconut source)
else:  #657 (line in Coconut source)
    @_coconut_tco  #657 (line in Coconut source)
    @_coconut_mark_as_match  #658 (line in Coconut source)
    def _alt(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #657 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #657 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #657 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #657 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #657 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #657 (line in Coconut source)
        if TYPE_CHECKING:  #657 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #657 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #657 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #657 (line in Coconut source)
        if not _coconut_match_check_10:  #660 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #660 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #660 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #660 (line in Coconut source)
            if TYPE_CHECKING:  #660 (line in Coconut source)
                x = _coconut_sentinel  #660 (line in Coconut source)
                y = _coconut_sentinel  #660 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #660 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #660 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #660 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_98  #660 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_99  #660 (line in Coconut source)
                if not _coconut_match_kwargs:  #660 (line in Coconut source)
                    _coconut_match_check_10 = True  #660 (line in Coconut source)
            if _coconut_match_check_10:  #660 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #660 (line in Coconut source)
                    x = _coconut_match_set_name_x  #660 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #660 (line in Coconut source)
                    y = _coconut_match_set_name_y  #660 (line in Coconut source)
            if _coconut_match_check_10 and not ((hasattr)(x, "__alt__")):  #660 (line in Coconut source)
                _coconut_match_check_10 = False  #660 (line in Coconut source)

            if _coconut_match_check_10:  #660 (line in Coconut source)

                    if TYPE_CHECKING:  #660 (line in Coconut source)
                        assert (hasattr)(x, "__alt__")  #660 (line in Coconut source)
                    return _coconut_tail_call_of(x.__alt__)(y)  #660 (line in Coconut source)

        if not _coconut_match_check_10:  #661 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #661 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #661 (line in Coconut source)
            if TYPE_CHECKING:  #661 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #661 (line in Coconut source)
                y = _coconut_sentinel  #661 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #661 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (Fail, Empty)):  #661 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #661 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_100  #661 (line in Coconut source)
                    if not _coconut_match_kwargs:  #661 (line in Coconut source)
                        _coconut_match_check_10 = True  #661 (line in Coconut source)
            if _coconut_match_check_10:  #661 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #661 (line in Coconut source)
                    y = _coconut_match_set_name_y  #661 (line in Coconut source)

            if _coconut_match_check_10:  #661 (line in Coconut source)

                    return y  #661 (line in Coconut source)

        if not _coconut_match_check_10:  #662 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #662 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #662 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #662 (line in Coconut source)
            if TYPE_CHECKING:  #662 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #662 (line in Coconut source)
                x = _coconut_sentinel  #662 (line in Coconut source)
                y = _coconut_sentinel  #662 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #662 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #662 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #662 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_101, (str, bytes, list, tuple)):  #662 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_101  #662 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_102  #662 (line in Coconut source)
                    if not _coconut_match_kwargs:  #662 (line in Coconut source)
                        _coconut_match_check_10 = True  #662 (line in Coconut source)
            if _coconut_match_check_10:  #662 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #662 (line in Coconut source)
                    x = _coconut_match_set_name_x  #662 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #662 (line in Coconut source)
                    y = _coconut_match_set_name_y  #662 (line in Coconut source)

            if _coconut_match_check_10:  #662 (line in Coconut source)

                    return x + y  #662 (line in Coconut source)

        if not _coconut_match_check_10:  #663 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #663 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #663 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #663 (line in Coconut source)
            if TYPE_CHECKING:  #663 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #663 (line in Coconut source)
                x = _coconut_sentinel  #663 (line in Coconut source)
                y = _coconut_sentinel  #663 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #663 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #663 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #663 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_103, _Iterator):  #663 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_103  #663 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_104  #663 (line in Coconut source)
                    if not _coconut_match_kwargs:  #663 (line in Coconut source)
                        _coconut_match_check_10 = True  #663 (line in Coconut source)
            if _coconut_match_check_10:  #663 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #663 (line in Coconut source)
                    x = _coconut_match_set_name_x  #663 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #663 (line in Coconut source)
                    y = _coconut_match_set_name_y  #663 (line in Coconut source)

            if _coconut_match_check_10:  #663 (line in Coconut source)

                    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #663 (line in Coconut source)

        if not _coconut_match_check_10:  #664 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #664 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #664 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #664 (line in Coconut source)
            if TYPE_CHECKING:  #664 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #664 (line in Coconut source)
                x = _coconut_sentinel  #664 (line in Coconut source)
                y = _coconut_sentinel  #664 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #664 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #664 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #664 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_105, _Iterable):  #664 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_105  #664 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_106  #664 (line in Coconut source)
                    if not _coconut_match_kwargs:  #664 (line in Coconut source)
                        _coconut_match_check_10 = True  #664 (line in Coconut source)
            if _coconut_match_check_10:  #664 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #664 (line in Coconut source)
                    x = _coconut_match_set_name_x  #664 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #664 (line in Coconut source)
                    y = _coconut_match_set_name_y  #664 (line in Coconut source)

            if _coconut_match_check_10:  #664 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #664 (line in Coconut source)

        if not _coconut_match_check_10:  #665 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #665 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #665 (line in Coconut source)
            if TYPE_CHECKING:  #665 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #665 (line in Coconut source)
                x = _coconut_sentinel  #665 (line in Coconut source)
            if (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #665 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #665 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_107  #665 (line in Coconut source)
                if not _coconut_match_kwargs:  #665 (line in Coconut source)
                    _coconut_match_check_10 = True  #665 (line in Coconut source)
            if _coconut_match_check_10:  #665 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #665 (line in Coconut source)
                    x = _coconut_match_set_name_x  #665 (line in Coconut source)

            if _coconut_match_check_10:  #665 (line in Coconut source)

                    return _coconut_tail_call_of(_no_instance)("Alternative", x)  #665 (line in Coconut source)



        if _coconut_match_check_10 is False:  #657 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alt:', _coconut_match_args)  #657 (line in Coconut source)




if TYPE_CHECKING:  #668 (line in Coconut source)
    def alt(x: T.Any, y: T.Any) -> T.Any:  #668 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #668 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #668 (line in Coconut source)
else:  #668 (line in Coconut source)
    @_coconut_mark_as_match  #668 (line in Coconut source)
    def alt(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #668 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #668 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #668 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #668 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #668 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #668 (line in Coconut source)
        if TYPE_CHECKING:  #668 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #668 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #668 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #668 (line in Coconut source)
        if not _coconut_match_check_11:  #676 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #676 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #676 (line in Coconut source)
            if TYPE_CHECKING:  #676 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_sentinel  #676 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_sentinel  #676 (line in Coconut source)
                y = _coconut_sentinel  #676 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #676 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[0]  #676 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #676 (line in Coconut source)
                _coconut_match_temp_111 = Empty  #676 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_110  #676 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_108, _coconut_match_temp_111)):  #676 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut.getattr(_coconut_match_temp_111, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_111, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_111)  #676 (line in Coconut source)
                    if not _coconut_match_kwargs:  #676 (line in Coconut source)
                        _coconut_match_check_11 = True  #676 (line in Coconut source)
            if _coconut_match_check_11:  #676 (line in Coconut source)
                _coconut_match_check_11 = False  #676 (line in Coconut source)
                if not _coconut_match_check_11:  #676 (line in Coconut source)
                    if _coconut_match_temp_109:  #676 (line in Coconut source)
                        if TYPE_CHECKING:  #676 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_108, Empty)  #676 (line in Coconut source)
                        _coconut_match_temp_112 = (_coconut_tuple_len(_coconut_match_temp_108) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_108, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_108) <= _coconut.len(_coconut.getattr(_coconut_match_temp_108, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_108, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_108, i) == _coconut.getattr(_coconut_match_temp_108, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_108, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_108, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_108) == 0  #676 (line in Coconut source)
                        if _coconut_match_temp_112:  #676 (line in Coconut source)
                            _coconut_match_check_11 = True  #676 (line in Coconut source)

                if not _coconut_match_check_11 and not TYPE_CHECKING:  #676 (line in Coconut source)
                    if not _coconut_match_temp_109:  #676 (line in Coconut source)
                        _coconut_match_temp_113 = _coconut_self_match(Empty, _coconut_match_temp_108)  #676 (line in Coconut source)
                        _coconut_match_check_11 = True  #676 (line in Coconut source)
                    if _coconut_match_check_11:  #676 (line in Coconut source)
                        _coconut_match_check_11 = False  #676 (line in Coconut source)
                        if not _coconut_match_check_11 and not TYPE_CHECKING:  #676 (line in Coconut source)
                            if _coconut_match_temp_113:  #676 (line in Coconut source)
                                _coconut_match_check_11 = True  #676 (line in Coconut source)

                        if not _coconut_match_check_11:  #676 (line in Coconut source)
                            if not _coconut_match_temp_113:  #676 (line in Coconut source)
                                _coconut_match_check_11 = True  #676 (line in Coconut source)




            if _coconut_match_check_11:  #676 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #676 (line in Coconut source)
                    y = _coconut_match_set_name_y  #676 (line in Coconut source)

            if _coconut_match_check_11:  #676 (line in Coconut source)

                    return y  #676 (line in Coconut source)

        if not _coconut_match_check_11:  #677 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[1], Empty)):  #677 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #677 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #677 (line in Coconut source)
                if TYPE_CHECKING:  #677 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #677 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_sentinel  #677 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_sentinel  #677 (line in Coconut source)
                    x = _coconut_sentinel  #677 (line in Coconut source)
                if (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #677 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #677 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[1]  #677 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_116  #677 (line in Coconut source)
                    _coconut_match_temp_117 = Empty  #677 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_114, _coconut_match_temp_117)):  #677 (line in Coconut source)
                        _coconut_match_temp_115 = _coconut.getattr(_coconut_match_temp_117, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_117, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_117)  #677 (line in Coconut source)
                        if not _coconut_match_kwargs:  #677 (line in Coconut source)
                            _coconut_match_check_11 = True  #677 (line in Coconut source)
                if _coconut_match_check_11:  #677 (line in Coconut source)
                    _coconut_match_check_11 = False  #677 (line in Coconut source)
                    if not _coconut_match_check_11:  #677 (line in Coconut source)
                        if _coconut_match_temp_115:  #677 (line in Coconut source)
                            if TYPE_CHECKING:  #677 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_114, Empty)  #677 (line in Coconut source)
                            _coconut_match_temp_118 = (_coconut_tuple_len(_coconut_match_temp_114) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_114, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_114) <= _coconut.len(_coconut.getattr(_coconut_match_temp_114, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_114, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_114, i) == _coconut.getattr(_coconut_match_temp_114, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_114, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_114, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_114) == 0  #677 (line in Coconut source)
                            if _coconut_match_temp_118:  #677 (line in Coconut source)
                                _coconut_match_check_11 = True  #677 (line in Coconut source)

                    if not _coconut_match_check_11 and not TYPE_CHECKING:  #677 (line in Coconut source)
                        if not _coconut_match_temp_115:  #677 (line in Coconut source)
                            _coconut_match_temp_119 = _coconut_self_match(Empty, _coconut_match_temp_114)  #677 (line in Coconut source)
                            _coconut_match_check_11 = True  #677 (line in Coconut source)
                        if _coconut_match_check_11:  #677 (line in Coconut source)
                            _coconut_match_check_11 = False  #677 (line in Coconut source)
                            if not _coconut_match_check_11 and not TYPE_CHECKING:  #677 (line in Coconut source)
                                if _coconut_match_temp_119:  #677 (line in Coconut source)
                                    _coconut_match_check_11 = True  #677 (line in Coconut source)

                            if not _coconut_match_check_11:  #677 (line in Coconut source)
                                if not _coconut_match_temp_119:  #677 (line in Coconut source)
                                    _coconut_match_check_11 = True  #677 (line in Coconut source)




                if _coconut_match_check_11:  #677 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #677 (line in Coconut source)
                        x = _coconut_match_set_name_x  #677 (line in Coconut source)

            if _coconut_match_check_11:  #677 (line in Coconut source)

                    return x  #677 (line in Coconut source)

        if not _coconut_match_check_11:  #678 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #678 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #678 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #678 (line in Coconut source)
            if TYPE_CHECKING:  #678 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #678 (line in Coconut source)
                x = _coconut_sentinel  #678 (line in Coconut source)
                y = _coconut_sentinel  #678 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #678 (line in Coconut source)
                _coconut_match_temp_120 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #678 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #678 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_120  #678 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_121  #678 (line in Coconut source)
                if not _coconut_match_kwargs:  #678 (line in Coconut source)
                    _coconut_match_check_11 = True  #678 (line in Coconut source)
            if _coconut_match_check_11:  #678 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #678 (line in Coconut source)
                    x = _coconut_match_set_name_x  #678 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #678 (line in Coconut source)
                    y = _coconut_match_set_name_y  #678 (line in Coconut source)

            if _coconut_match_check_11:  #678 (line in Coconut source)

                    return (lambda rx: _alt(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #678 (line in Coconut source)



        if _coconut_match_check_11 is False:  #668 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def alt:', _coconut_match_args)  #668 (line in Coconut source)




mplus = alt  #681 (line in Coconut source)

#: mzero :: MonadPlus m => m a
mzero: T.Any = empty  #684 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #684 (line in Coconut source)


@_coconut_tco  #687 (line in Coconut source)
def guard(cond: bool) -> T.Any:  #687 (line in Coconut source)
    """
    guard :: Alternative f => Bool -> f ()
    """  #690 (line in Coconut source)
    if cond:  #691 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #691 (line in Coconut source)
    return empty  #691 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guard)  #687 (line in Coconut source)


@_coconut_tco  #694 (line in Coconut source)
def optional(xs: T.Any) -> T.Any:  #694 (line in Coconut source)
    """
    import Control.Applicative
    optional :: Alternative f => f a -> f (Maybe a)
    """  #698 (line in Coconut source)
    from prelude.base.types import Just  #699 (line in Coconut source)
    from prelude.base.types import nothing  #699 (line in Coconut source)
    return _coconut_tail_call_of((alt))(fmap(Just, xs), pure(nothing))  #700 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #694 (line in Coconut source)


__all__ = ["bot", "Polymorphic", "Pure", "Fail", "Mempty", "Empty", "Deferred", "Lift", "LiftIO", "lift", "liftIO", "rebuild", "pure_as", "fail_as", "mempty_as", "empty_as", "mempty", "empty", "pure", "return_", "fail", "asTypeOf", "SupportsFmap", "fmap", "fmapConst", "fmapFlipped", "fmapConstFlipped", "void", "ap", "liftA", "liftA2", "liftA3", "seqAr", "seqAl", "apFlipped", "SupportsBind", "bind", "bindFrom", "seqM", "join", "kleisli", "kleisliFrom", "liftM", "liftM2", "mappend", "mconcat", "sconcat", "stimes", "alt", "mplus", "mzero", "guard", "optional"]  #703 (line in Coconut source)
