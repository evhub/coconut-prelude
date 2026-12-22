#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd8e151bf

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../prelude-source/base/classes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The core type class machinery of coconut-prelude.

Haskell's type classes are implemented as functions that dispatch on magic
methods, falling back on sensible default instances for Python's built-in
types. To make a type an instance of a class, define the corresponding magic
methods on it (or, for a type defined elsewhere, declare an @instance):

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

A Monad should also have Monadic[A] as a base class (where its results are
As), so that it can be awaited in a do block.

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
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #34 (line in Coconut source)
    import typing as T  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    try:  #34 (line in Coconut source)
        T = _coconut.typing  #34 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #34 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #34 (line in Coconut source)
from collections.abc import Iterable as _Iterable  #35 (line in Coconut source)
from collections.abc import Iterator as _Iterator  #35 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #35 (line in Coconut source)

from prelude.base.instances import declares  #41 (line in Coconut source)
from prelude.base.instances import defines  #41 (line in Coconut source)
from prelude.base.instances import method  #41 (line in Coconut source)
from prelude.base.instances import noInstance  #41 (line in Coconut source)


# Coconut's built-in fmap, before we shadow it
_builtin_fmap: T.Any = fmap  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)


# Bottom:
bot: T.Any = T.cast(T.Any, ...)  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)


# Do notation:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #55 (line in Coconut source)
class Monadic(_coconut.typing.Generic[_coconut_typevar_A_0]):  #55 (line in Coconut source)
    """
    Base class of the monads (whose results are As), which lets them be
    awaited in an @do async def block: x = await m is Haskell's x <- m
    (see do).
    """  #60 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)

    def __await__(self) -> T.Generator[T.Any, T.Any, _coconut_typevar_A_0]:  #63 (line in Coconut source)
        return (yield self)  #64 (line in Coconut source)


# Placeholders for return-type polymorphism:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #64 (line in Coconut source)

class Polymorphic(Monadic[T.Any]):  #70 (line in Coconut source)
    """
    Base class of the placeholder values pure(x), fail(msg), mempty, and
    empty, whose concrete type is decided by the values they are combined with.
    """  #74 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)

    def resolve_as(self, example: T.Any) -> T.Any:  #77 (line in Coconut source)
        """Convert this placeholder into a value of the same type as example."""  #78 (line in Coconut source)
        raise NotImplementedError  #79 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #79 (line in Coconut source)

def _type_of(example: T.Any) -> type:  #82 (line in Coconut source)
    return example if (isinstance)(example, type) else type(example)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_of)  #82 (line in Coconut source)


def _is_plain_tuple(example: T.Any) -> bool:  #86 (line in Coconut source)
    return _type_of(example) is tuple  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_plain_tuple)  #86 (line in Coconut source)


def _is_function(obj: T.Any) -> bool:  #90 (line in Coconut source)
    """Whether obj should get the function (reader) instances."""  #91 (line in Coconut source)
    return callable(obj) and not (isinstance)(obj, (_Iterable, Polymorphic))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_function)  #90 (line in Coconut source)


def _is_subtype(example: T.Any, classes: _coconut.typing.Union[type, T.Tuple[type, ...]]) -> bool:  #95 (line in Coconut source)
    return (issubclass)(_type_of(example), classes)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subtype)  #95 (line in Coconut source)


if TYPE_CHECKING:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def rebuild(example: T.Any, items: _coconut.typing.Iterable[T.Any]) -> T.Any:  #99 (line in Coconut source)
        """Build a container like example (an instance or a type) holding items."""  #99 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    @_coconut_mark_as_match  #100 (line in Coconut source)
    def rebuild(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)
        """Build a container like example (an instance or a type) holding items."""  #99 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #99 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #99 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #99 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #99 (line in Coconut source)
        if TYPE_CHECKING:  #99 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #99 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #99 (line in Coconut source)
        if not _coconut_match_check_0:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #103 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #103 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #103 (line in Coconut source)
            if TYPE_CHECKING:  #103 (line in Coconut source)
                example = _coconut_sentinel  #103 (line in Coconut source)
                items = _coconut_sentinel  #103 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #103 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #103 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_0  #103 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_1  #103 (line in Coconut source)
                if not _coconut_match_kwargs:  #103 (line in Coconut source)
                    _coconut_match_check_0 = True  #103 (line in Coconut source)
            if _coconut_match_check_0:  #103 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #103 (line in Coconut source)
                    example = _coconut_match_set_name_example  #103 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #103 (line in Coconut source)
                    items = _coconut_match_set_name_items  #103 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_subtype(example, str)):  #103 (line in Coconut source)
                _coconut_match_check_0 = False  #103 (line in Coconut source)

            if _coconut_match_check_0:  #103 (line in Coconut source)

                    if TYPE_CHECKING:  #103 (line in Coconut source)
                        assert _is_subtype(example, str)  #103 (line in Coconut source)
                    chars = tuple(items)  #104 (line in Coconut source)
                    return "".join(chars) if all(((isinstance)(c, str) and len(c) == 1 for c in chars)) else list(chars)  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #106 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #106 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #106 (line in Coconut source)
                example = _coconut_sentinel  #106 (line in Coconut source)
                items = _coconut_sentinel  #106 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #106 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #106 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_2  #106 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_3  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #106 (line in Coconut source)
                    example = _coconut_match_set_name_example  #106 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #106 (line in Coconut source)
                    items = _coconut_match_set_name_items  #106 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_subtype(example, (bytes, bytearray))):  #106 (line in Coconut source)
                _coconut_match_check_0 = False  #106 (line in Coconut source)

            if _coconut_match_check_0:  #106 (line in Coconut source)

                    if TYPE_CHECKING:  #106 (line in Coconut source)
                        assert _is_subtype(example, (bytes, bytearray))  #106 (line in Coconut source)
                    byte_values = tuple(items)  #107 (line in Coconut source)
                    if not all(((isinstance)(b, int) and 0 <= b < 256 for b in byte_values)):  #108 (line in Coconut source)
                        return list(byte_values)  #108 (line in Coconut source)
                    if _is_subtype(example, bytearray):  #108 (line in Coconut source)
                        return _coconut_tail_call_of(bytearray)(byte_values)  #108 (line in Coconut source)
                    return bytes(byte_values)  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #113 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #113 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #113 (line in Coconut source)
            if TYPE_CHECKING:  #113 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #113 (line in Coconut source)
                example = _coconut_sentinel  #113 (line in Coconut source)
                items = _coconut_sentinel  #113 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #113 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #113 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  #113 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_5  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #113 (line in Coconut source)
                    example = _coconut_match_set_name_example  #113 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #113 (line in Coconut source)
                    items = _coconut_match_set_name_items  #113 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_subtype(example, range)):  #113 (line in Coconut source)
                _coconut_match_check_0 = False  #113 (line in Coconut source)

            if _coconut_match_check_0:  #113 (line in Coconut source)

                    if TYPE_CHECKING:  #113 (line in Coconut source)
                        assert _is_subtype(example, range)  #113 (line in Coconut source)
                    return list(items)  #113 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  # type: ignore  #114 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  # type: ignore  #114 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  # type: ignore  #114 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #114 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #114 (line in Coconut source)
                example = _coconut_sentinel  # type: ignore  #114 (line in Coconut source)
                items = _coconut_sentinel  # type: ignore  #114 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  # type: ignore  #114 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  # type: ignore  #114 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  # type: ignore  #114 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_6  # type: ignore  #114 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_7  # type: ignore  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #114 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #114 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #114 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  # type: ignore  #114 (line in Coconut source)
                    example = _coconut_match_set_name_example  # type: ignore  #114 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  # type: ignore  #114 (line in Coconut source)
                    items = _coconut_match_set_name_items  # type: ignore  #114 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_subtype(example, _Mapping)):  # type: ignore  #114 (line in Coconut source)
                _coconut_match_check_0 = False  # type: ignore  #114 (line in Coconut source)

            if _coconut_match_check_0:  # type: ignore  #114 (line in Coconut source)

                    if TYPE_CHECKING:  # type: ignore  #114 (line in Coconut source)
                        assert _is_subtype(example, _Mapping)  # type: ignore  #114 (line in Coconut source)
                    return _coconut_tail_call_of(_type_of(example))(items)  # type: ignore  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #115 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #115 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                example = _coconut_sentinel  #115 (line in Coconut source)
                items = _coconut_sentinel  #115 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #115 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #115 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_8  #115 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_9  #115 (line in Coconut source)
                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                    _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #115 (line in Coconut source)
                    example = _coconut_match_set_name_example  #115 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #115 (line in Coconut source)
                    items = _coconut_match_set_name_items  #115 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_subtype(example, _Iterator) or not _is_subtype(example, _Iterable)):  #115 (line in Coconut source)
                _coconut_match_check_0 = False  #115 (line in Coconut source)

            if _coconut_match_check_0:  #115 (line in Coconut source)

                    if TYPE_CHECKING:  #115 (line in Coconut source)
                        assert _is_subtype(example, _Iterator) or not _is_subtype(example, _Iterable)  #115 (line in Coconut source)
                    return iter(tuple(items))  #115 (line in Coconut source)

        if not _coconut_match_check_0:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #116 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #116 (line in Coconut source)
                example = _coconut_sentinel  #116 (line in Coconut source)
                items = _coconut_sentinel  #116 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #116 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #116 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_10  #116 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_11  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_match_check_0:  #116 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #116 (line in Coconut source)
                    example = _coconut_match_set_name_example  #116 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #116 (line in Coconut source)
                    items = _coconut_match_set_name_items  #116 (line in Coconut source)

            if _coconut_match_check_0:  #116 (line in Coconut source)

                    return makedata(_type_of(example), *items, fallback_to_init=True)  #116 (line in Coconut source)



        if _coconut_match_check_0 is False:  #99 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rebuild:', _coconut_match_args)  #99 (line in Coconut source)




def is_expected(x: T.Any) -> bool:  #119 (line in Coconut source)
    """
    Whether x is a Coconut Expected. Each separately compiled Coconut package
    has its own Expected class, so this recognizes any of them by interface.
    """  #123 (line in Coconut source)
    return (isinstance)(x, Expected) or (type(x).__name__ == "Expected" and (hasattr)(x, "and_then") and (hasattr)(x, "result_or_else"))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_expected)  #119 (line in Coconut source)


def _function_value(example: T.Any) -> bool:  #131 (line in Coconut source)
    """Whether example is a function (rather than a type), for the function instances."""  #132 (line in Coconut source)
    return _is_function(example) and not (isinstance)(example, type)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_value)  #131 (line in Coconut source)


def _iterable_like(example: T.Any) -> bool:  #136 (line in Coconut source)
    """Whether example is an iterable or an iterable type, for the list instances."""  #137 (line in Coconut source)
    return (isinstance)(example, _Iterable) or _is_subtype(example, _Iterable)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iterable_like)  #136 (line in Coconut source)


if TYPE_CHECKING:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    def pure_as(x: T.Any, example: T.Any) -> T.Any:  #141 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #141 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #141 (line in Coconut source)
else:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    @_coconut_mark_as_match  #142 (line in Coconut source)
    def pure_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #141 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #141 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #141 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #141 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #141 (line in Coconut source)
        if TYPE_CHECKING:  #141 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #141 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #141 (line in Coconut source)
        if not _coconut_match_check_1:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #144 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #144 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                x = _coconut_sentinel  #144 (line in Coconut source)
                example = _coconut_sentinel  #144 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #144 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #144 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #144 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_13  #144 (line in Coconut source)
                if not _coconut_match_kwargs:  #144 (line in Coconut source)
                    _coconut_match_check_1 = True  #144 (line in Coconut source)
            if _coconut_match_check_1:  #144 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #144 (line in Coconut source)
                    x = _coconut_match_set_name_x  #144 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #144 (line in Coconut source)
                    example = _coconut_match_set_name_example  #144 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(example, "__pure__")):  #144 (line in Coconut source)
                _coconut_match_check_1 = False  #144 (line in Coconut source)

            if _coconut_match_check_1:  #144 (line in Coconut source)

                    if TYPE_CHECKING:  #144 (line in Coconut source)
                        assert (defines)(example, "__pure__")  #144 (line in Coconut source)
                    return _coconut_tail_call_of(method(example, "__pure__"))(x)  #144 (line in Coconut source)

        if not _coconut_match_check_1:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #145 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #145 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #145 (line in Coconut source)
                x = _coconut_sentinel  #145 (line in Coconut source)
                example = _coconut_sentinel  #145 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #145 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #145 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_15):  #145 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #145 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_15  #145 (line in Coconut source)
                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                        _coconut_match_check_1 = True  #145 (line in Coconut source)
            if _coconut_match_check_1:  #145 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #145 (line in Coconut source)
                    x = _coconut_match_set_name_x  #145 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #145 (line in Coconut source)
                    example = _coconut_match_set_name_example  #145 (line in Coconut source)

            if _coconut_match_check_1:  #145 (line in Coconut source)

                    return _coconut_tail_call_of(type(example))(x)  #145 (line in Coconut source)

        if not _coconut_match_check_1:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #146 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #146 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #146 (line in Coconut source)
                x = _coconut_sentinel  #146 (line in Coconut source)
                example = _coconut_sentinel  #146 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #146 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #146 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #146 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_17  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_1 = True  #146 (line in Coconut source)
            if _coconut_match_check_1:  #146 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #146 (line in Coconut source)
                    x = _coconut_match_set_name_x  #146 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #146 (line in Coconut source)
                    example = _coconut_match_set_name_example  #146 (line in Coconut source)
            if _coconut_match_check_1 and not (example is Expected):  #146 (line in Coconut source)
                _coconut_match_check_1 = False  #146 (line in Coconut source)

            if _coconut_match_check_1:  #146 (line in Coconut source)

                    if TYPE_CHECKING:  #146 (line in Coconut source)
                        assert example is Expected  #146 (line in Coconut source)
                    return _coconut_tail_call_of(Expected)(x)  #146 (line in Coconut source)

        if not _coconut_match_check_1:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #147 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #147 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #147 (line in Coconut source)
                x = _coconut_sentinel  #147 (line in Coconut source)
                example = _coconut_sentinel  #147 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #147 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #147 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_19):  #147 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #147 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_19  #147 (line in Coconut source)
                    if not _coconut_match_kwargs:  #147 (line in Coconut source)
                        _coconut_match_check_1 = True  #147 (line in Coconut source)
            if _coconut_match_check_1:  #147 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #147 (line in Coconut source)
                    x = _coconut_match_set_name_x  #147 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #147 (line in Coconut source)
                    example = _coconut_match_set_name_example  #147 (line in Coconut source)

            if _coconut_match_check_1:  #147 (line in Coconut source)

                    return const(x)  #147 (line in Coconut source)

        if not _coconut_match_check_1:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #148 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #148 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #148 (line in Coconut source)
                x = _coconut_sentinel  #148 (line in Coconut source)
                example = _coconut_sentinel  #148 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #148 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #148 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_21):  #148 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #148 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_21  #148 (line in Coconut source)
                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                        _coconut_match_check_1 = True  #148 (line in Coconut source)
            if _coconut_match_check_1:  #148 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #148 (line in Coconut source)
                    x = _coconut_match_set_name_x  #148 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #148 (line in Coconut source)
                    example = _coconut_match_set_name_example  #148 (line in Coconut source)

            if _coconut_match_check_1:  #148 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(example, (x,))  #148 (line in Coconut source)

        if not _coconut_match_check_1:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #149 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #149 (line in Coconut source)
                example = _coconut_sentinel  #149 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #149 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_22  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_1 = True  #149 (line in Coconut source)
            if _coconut_match_check_1:  #149 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #149 (line in Coconut source)
                    example = _coconut_match_set_name_example  #149 (line in Coconut source)

            if _coconut_match_check_1:  #149 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Applicative", example)  #149 (line in Coconut source)



        if _coconut_match_check_1 is False:  #141 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pure_as:', _coconut_match_args)  #141 (line in Coconut source)




if TYPE_CHECKING:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    def fail_as(msg: str, example: T.Any) -> T.Any:  #152 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #152 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #152 (line in Coconut source)
else:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    @_coconut_mark_as_match  #153 (line in Coconut source)
    def fail_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #152 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #152 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #152 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #152 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #152 (line in Coconut source)
        if TYPE_CHECKING:  #152 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #152 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #152 (line in Coconut source)
        if not _coconut_match_check_2:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #155 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #155 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                msg = _coconut_sentinel  #155 (line in Coconut source)
                example = _coconut_sentinel  #155 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #155 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #155 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_23  #155 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_24  #155 (line in Coconut source)
                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                    _coconut_match_check_2 = True  #155 (line in Coconut source)
            if _coconut_match_check_2:  #155 (line in Coconut source)
                if _coconut_match_set_name_msg is not _coconut_sentinel:  #155 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #155 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #155 (line in Coconut source)
                    example = _coconut_match_set_name_example  #155 (line in Coconut source)
            if _coconut_match_check_2 and not ((defines)(example, "__fail__")):  #155 (line in Coconut source)
                _coconut_match_check_2 = False  #155 (line in Coconut source)

            if _coconut_match_check_2:  #155 (line in Coconut source)

                    if TYPE_CHECKING:  #155 (line in Coconut source)
                        assert (defines)(example, "__fail__")  #155 (line in Coconut source)
                    return _coconut_tail_call_of(method(example, "__fail__"))(msg)  #155 (line in Coconut source)

        if not _coconut_match_check_2:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #156 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #156 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #156 (line in Coconut source)
                msg = _coconut_sentinel  #156 (line in Coconut source)
                example = _coconut_sentinel  #156 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #156 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #156 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_26):  #156 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_25  #156 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_26  #156 (line in Coconut source)
                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                        _coconut_match_check_2 = True  #156 (line in Coconut source)
            if _coconut_match_check_2:  #156 (line in Coconut source)
                if _coconut_match_set_name_msg is not _coconut_sentinel:  #156 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #156 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #156 (line in Coconut source)
                    example = _coconut_match_set_name_example  #156 (line in Coconut source)

            if _coconut_match_check_2:  #156 (line in Coconut source)

                    return _coconut_tail_call_of(type(example))(error=ValueError(msg))  #156 (line in Coconut source)

        if not _coconut_match_check_2:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #157 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #157 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #157 (line in Coconut source)
                msg = _coconut_sentinel  #157 (line in Coconut source)
                example = _coconut_sentinel  #157 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #157 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #157 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_27  #157 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_28  #157 (line in Coconut source)
                if not _coconut_match_kwargs:  #157 (line in Coconut source)
                    _coconut_match_check_2 = True  #157 (line in Coconut source)
            if _coconut_match_check_2:  #157 (line in Coconut source)
                if _coconut_match_set_name_msg is not _coconut_sentinel:  #157 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #157 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #157 (line in Coconut source)
                    example = _coconut_match_set_name_example  #157 (line in Coconut source)
            if _coconut_match_check_2 and not (example is Expected):  #157 (line in Coconut source)
                _coconut_match_check_2 = False  #157 (line in Coconut source)

            if _coconut_match_check_2:  #157 (line in Coconut source)

                    if TYPE_CHECKING:  #157 (line in Coconut source)
                        assert example is Expected  #157 (line in Coconut source)
                    return _coconut_tail_call_of(Expected)(error=ValueError(msg))  #157 (line in Coconut source)

        if not _coconut_match_check_2:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #158 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #158 (line in Coconut source)
                example = _coconut_sentinel  #158 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #158 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_29):  #158 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_29  #158 (line in Coconut source)
                    if not _coconut_match_kwargs:  #158 (line in Coconut source)
                        _coconut_match_check_2 = True  #158 (line in Coconut source)
            if _coconut_match_check_2:  #158 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #158 (line in Coconut source)
                    example = _coconut_match_set_name_example  #158 (line in Coconut source)

            if _coconut_match_check_2:  #158 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(example, ())  #158 (line in Coconut source)

        if not _coconut_match_check_2:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #159 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #159 (line in Coconut source)
                msg = _coconut_sentinel  #159 (line in Coconut source)
            if (_coconut_match_args_len == 2) and ("msg" not in _coconut_match_kwargs):  #159 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #159 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_30  #159 (line in Coconut source)
                if not _coconut_match_kwargs:  #159 (line in Coconut source)
                    _coconut_match_check_2 = True  #159 (line in Coconut source)
            if _coconut_match_check_2:  #159 (line in Coconut source)
                if _coconut_match_set_name_msg is not _coconut_sentinel:  #159 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #159 (line in Coconut source)

            if _coconut_match_check_2:  #159 (line in Coconut source)

                    raise ValueError(msg)  #160 (line in Coconut source)



        if _coconut_match_check_2 is False:  #152 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fail_as:', _coconut_match_args)  #152 (line in Coconut source)




if TYPE_CHECKING:  #163 (line in Coconut source)
    @_coconut_tco  #163 (line in Coconut source)
    def mempty_as(example: T.Any) -> T.Any:  #163 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #163 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #163 (line in Coconut source)
else:  #163 (line in Coconut source)
    @_coconut_tco  #163 (line in Coconut source)
    @_coconut_mark_as_match  #164 (line in Coconut source)
    def mempty_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #163 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #163 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #163 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #163 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #163 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #163 (line in Coconut source)
        if TYPE_CHECKING:  #163 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #163 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #163 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #163 (line in Coconut source)
        if not _coconut_match_check_3:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #166 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                example = _coconut_sentinel  #166 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #166 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_31  #166 (line in Coconut source)
                if not _coconut_match_kwargs:  #166 (line in Coconut source)
                    _coconut_match_check_3 = True  #166 (line in Coconut source)
            if _coconut_match_check_3:  #166 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #166 (line in Coconut source)
                    example = _coconut_match_set_name_example  #166 (line in Coconut source)
            if _coconut_match_check_3 and not ((defines)(example, "__mempty__")):  #166 (line in Coconut source)
                _coconut_match_check_3 = False  #166 (line in Coconut source)

            if _coconut_match_check_3:  #166 (line in Coconut source)

                    if TYPE_CHECKING:  #166 (line in Coconut source)
                        assert (defines)(example, "__mempty__")  #166 (line in Coconut source)
                    return _coconut_tail_call_of(method(example, "__mempty__"))()  #166 (line in Coconut source)

        if not _coconut_match_check_3:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #167 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #167 (line in Coconut source)
                example = _coconut_sentinel  #167 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #167 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_32  #167 (line in Coconut source)
                if not _coconut_match_kwargs:  #167 (line in Coconut source)
                    _coconut_match_check_3 = True  #167 (line in Coconut source)
            if _coconut_match_check_3:  #167 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #167 (line in Coconut source)
                    example = _coconut_match_set_name_example  #167 (line in Coconut source)
            if _coconut_match_check_3 and not (example is None or example is type(None)):  #167 (line in Coconut source)
                _coconut_match_check_3 = False  #167 (line in Coconut source)

            if _coconut_match_check_3:  #167 (line in Coconut source)

                    if TYPE_CHECKING:  #167 (line in Coconut source)
                        assert example is None or example is type(None)  #167 (line in Coconut source)
                    return None  #167 (line in Coconut source)

        if not _coconut_match_check_3:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #168 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #168 (line in Coconut source)
                example = _coconut_sentinel  #168 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #168 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_33  #168 (line in Coconut source)
                if not _coconut_match_kwargs:  #168 (line in Coconut source)
                    _coconut_match_check_3 = True  #168 (line in Coconut source)
            if _coconut_match_check_3:  #168 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #168 (line in Coconut source)
                    example = _coconut_match_set_name_example  #168 (line in Coconut source)
            if _coconut_match_check_3 and not (_is_plain_tuple(example) and not (isinstance)(example, type)):  #168 (line in Coconut source)
                _coconut_match_check_3 = False  #168 (line in Coconut source)

            if _coconut_match_check_3:  #168 (line in Coconut source)

                    if TYPE_CHECKING:  #168 (line in Coconut source)
                        assert _is_plain_tuple(example) and not (isinstance)(example, type)  #168 (line in Coconut source)
                    return tuple((mempty_as(x) for x in example))  #168 (line in Coconut source)

        if not _coconut_match_check_3:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #169 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #169 (line in Coconut source)
            if TYPE_CHECKING:  #169 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #169 (line in Coconut source)
                example = _coconut_sentinel  #169 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #169 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_34):  #169 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_34  #169 (line in Coconut source)
                    if not _coconut_match_kwargs:  #169 (line in Coconut source)
                        _coconut_match_check_3 = True  #169 (line in Coconut source)
            if _coconut_match_check_3:  #169 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #169 (line in Coconut source)
                    example = _coconut_match_set_name_example  #169 (line in Coconut source)

            if _coconut_match_check_3:  #169 (line in Coconut source)

                    return const(mempty)  #169 (line in Coconut source)

        if not _coconut_match_check_3:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #170 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #170 (line in Coconut source)
                example = _coconut_sentinel  #170 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #170 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_35  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_3 = True  #170 (line in Coconut source)
            if _coconut_match_check_3:  #170 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #170 (line in Coconut source)
                    example = _coconut_match_set_name_example  #170 (line in Coconut source)
            if _coconut_match_check_3 and not (_is_subtype(example, (bool, int, float, complex))):  #170 (line in Coconut source)
                _coconut_match_check_3 = False  #170 (line in Coconut source)

            if _coconut_match_check_3:  #170 (line in Coconut source)

                    if TYPE_CHECKING:  #170 (line in Coconut source)
                        assert _is_subtype(example, (bool, int, float, complex))  #170 (line in Coconut source)
                    raise TypeError("numbers have multiple Monoid instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #171 (line in Coconut source)

        if not _coconut_match_check_3:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #174 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #174 (line in Coconut source)
            if TYPE_CHECKING:  #174 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #174 (line in Coconut source)
                example = _coconut_sentinel  #174 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #174 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_36):  #174 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_36  #174 (line in Coconut source)
                    if not _coconut_match_kwargs:  #174 (line in Coconut source)
                        _coconut_match_check_3 = True  #174 (line in Coconut source)
            if _coconut_match_check_3:  #174 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #174 (line in Coconut source)
                    example = _coconut_match_set_name_example  #174 (line in Coconut source)

            if _coconut_match_check_3:  #174 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(example, ())  #174 (line in Coconut source)

        if not _coconut_match_check_3:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #175 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #175 (line in Coconut source)
            if TYPE_CHECKING:  #175 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #175 (line in Coconut source)
                example = _coconut_sentinel  #175 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #175 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_37  #175 (line in Coconut source)
                if not _coconut_match_kwargs:  #175 (line in Coconut source)
                    _coconut_match_check_3 = True  #175 (line in Coconut source)
            if _coconut_match_check_3:  #175 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #175 (line in Coconut source)
                    example = _coconut_match_set_name_example  #175 (line in Coconut source)

            if _coconut_match_check_3:  #175 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Monoid", example)  #175 (line in Coconut source)



        if _coconut_match_check_3 is False:  #163 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mempty_as:', _coconut_match_args)  #163 (line in Coconut source)




if TYPE_CHECKING:  #178 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    def empty_as(example: T.Any) -> T.Any:  #178 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #178 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #178 (line in Coconut source)
else:  #178 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    @_coconut_mark_as_match  #179 (line in Coconut source)
    def empty_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #178 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #178 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #178 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #178 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #178 (line in Coconut source)
        if TYPE_CHECKING:  #178 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #178 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #178 (line in Coconut source)
        if not _coconut_match_check_4:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #181 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #181 (line in Coconut source)
            if TYPE_CHECKING:  #181 (line in Coconut source)
                example = _coconut_sentinel  #181 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #181 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_38  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_4 = True  #181 (line in Coconut source)
            if _coconut_match_check_4:  #181 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #181 (line in Coconut source)
                    example = _coconut_match_set_name_example  #181 (line in Coconut source)
            if _coconut_match_check_4 and not ((defines)(example, "__empty__")):  #181 (line in Coconut source)
                _coconut_match_check_4 = False  #181 (line in Coconut source)

            if _coconut_match_check_4:  #181 (line in Coconut source)

                    if TYPE_CHECKING:  #181 (line in Coconut source)
                        assert (defines)(example, "__empty__")  #181 (line in Coconut source)
                    return _coconut_tail_call_of(method(example, "__empty__"))()  #181 (line in Coconut source)

        if not _coconut_match_check_4:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #182 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #182 (line in Coconut source)
            if TYPE_CHECKING:  #182 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #182 (line in Coconut source)
                example = _coconut_sentinel  #182 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #182 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_39):  #182 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_39  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_4 = True  #182 (line in Coconut source)
            if _coconut_match_check_4:  #182 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #182 (line in Coconut source)
                    example = _coconut_match_set_name_example  #182 (line in Coconut source)

            if _coconut_match_check_4:  #182 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(example, ())  #182 (line in Coconut source)

        if not _coconut_match_check_4:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #183 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #183 (line in Coconut source)
            if TYPE_CHECKING:  #183 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #183 (line in Coconut source)
                example = _coconut_sentinel  #183 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #183 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_40  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_4 = True  #183 (line in Coconut source)
            if _coconut_match_check_4:  #183 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #183 (line in Coconut source)
                    example = _coconut_match_set_name_example  #183 (line in Coconut source)

            if _coconut_match_check_4:  #183 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Alternative", example)  #183 (line in Coconut source)



        if _coconut_match_check_4 is False:  #178 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def empty_as:', _coconut_match_args)  #178 (line in Coconut source)




class Pure(_coconut.collections.namedtuple("Pure", ('val',)), Polymorphic):  #186 (line in Coconut source)
    """
    pure(x) before it knows what Applicative it's in;
    resolved using the __pure__ method (see asTypeOf)
    """  #190 (line in Coconut source)

    __slots__ = ()  #186 (line in Coconut source)
    _coconut_is_data = True  #186 (line in Coconut source)
    __match_args__ = ('val',)  #186 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #186 (line in Coconut source)
    def __eq__(self, other):  #186 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #186 (line in Coconut source)
    def __hash__(self):  #186 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #186 (line in Coconut source)
    if not TYPE_CHECKING:  #186 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #186 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #186 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #186 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (val,) = _coconut.data_field_getters(1)  #186 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #186 (line in Coconut source)

    @_coconut_tco  #192 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #192 (line in Coconut source)
        return _coconut_tail_call_of(pure_as)(self.val, example)  #193 (line in Coconut source)


    @_coconut_tco  #195 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #195 (line in Coconut source)
        return _coconut_tail_call_of(Pure)(func(self.val))  #196 (line in Coconut source)


    @_coconut_tco  #198 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #198 (line in Coconut source)
        return _coconut_tail_call_of(func)(self.val)  #199 (line in Coconut source)


    def __call__(self, *args: T.Any, **kwargs: T.Any) -> T.Any:  #201 (line in Coconut source)
        """pure in the function (reader) Applicative ignores its argument"""  #202 (line in Coconut source)
        return self.val  #203 (line in Coconut source)


    def __repr__(self) -> str:  #205 (line in Coconut source)
        return "pure(" + repr(self.val) + ")"  #206 (line in Coconut source)



class Fail(_coconut.collections.namedtuple("Fail", ('msg',)), Polymorphic):  #209 (line in Coconut source)
    """
    fail(msg) before it knows what MonadFail it's in;
    resolved using the __fail__ method (see asTypeOf)
    """  #213 (line in Coconut source)

    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('msg',)  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)

    @_coconut_tco  #215 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #215 (line in Coconut source)
        return _coconut_tail_call_of(fail_as)(self.msg, example)  #216 (line in Coconut source)


    def __bool__(self) -> bool:  #218 (line in Coconut source)
        return False  #218 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #220 (line in Coconut source)
        return self  #220 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #222 (line in Coconut source)
        return self  #222 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #224 (line in Coconut source)
        return ()  #224 (line in Coconut source)


    def __repr__(self) -> str:  #226 (line in Coconut source)
        return "fail(" + repr(self.msg) + ")"  #227 (line in Coconut source)



class Deferred(_coconut.collections.namedtuple("Deferred", ('inner', 'op')), Polymorphic):  #230 (line in Coconut source)
    """
    The result of fmap or bind on a placeholder that can't be applied until
    the placeholder's type is known (like lift(m) or liftIO(io)); resolving
    it resolves inner and then applies op.
    """  #235 (line in Coconut source)

    __slots__ = ()  #230 (line in Coconut source)
    _coconut_is_data = True  #230 (line in Coconut source)
    __match_args__ = ('inner', 'op')  #230 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #230 (line in Coconut source)
    def __eq__(self, other):  #230 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #230 (line in Coconut source)
    def __hash__(self):  #230 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #230 (line in Coconut source)
    if not TYPE_CHECKING:  #230 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #230 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #230 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #230 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, op,) = _coconut.data_field_getters(2)  #230 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #230 (line in Coconut source)

    @_coconut_tco  #237 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #237 (line in Coconut source)
        return _coconut_tail_call_of(self.op)((asTypeOf)(self.inner, example))  #238 (line in Coconut source)


    @_coconut_tco  #240 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #240 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_partial(fmap, func))  #241 (line in Coconut source)


    @_coconut_tco  #243 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #243 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #244 (line in Coconut source)


    def __repr__(self) -> str:  #246 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #246 (line in Coconut source)



class Lift(_coconut.collections.namedtuple("Lift", ('m',)), Polymorphic):  #249 (line in Coconut source)
    """
    lift(m) before it knows what monad transformer it's lifting into;
    resolved using the __lift__ method (see asTypeOf)
    """  #253 (line in Coconut source)

    __slots__ = ()  #249 (line in Coconut source)
    _coconut_is_data = True  #249 (line in Coconut source)
    __match_args__ = ('m',)  #249 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #249 (line in Coconut source)
    def __eq__(self, other):  #249 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #249 (line in Coconut source)
    def __hash__(self):  #249 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #249 (line in Coconut source)
    if not TYPE_CHECKING:  #249 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #249 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #249 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #249 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #249 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #249 (line in Coconut source)

    @_coconut_tco  #255 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #255 (line in Coconut source)
        if (defines)(example, "__lift__"):  #256 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__lift__"))(self.m)  #256 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadTrans", example)  #256 (line in Coconut source)


    @_coconut_tco  #258 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #258 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_partial(fmap, func))  #259 (line in Coconut source)


    @_coconut_tco  #261 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #261 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #262 (line in Coconut source)


    def __repr__(self) -> str:  #264 (line in Coconut source)
        return "lift(" + repr(self.m) + ")"  #264 (line in Coconut source)



class LiftIO(_coconut.collections.namedtuple("LiftIO", ('io',)), Polymorphic):  #267 (line in Coconut source)
    """
    liftIO(io) before it knows what monad it's lifting into;
    resolved using the __liftIO__ method (see asTypeOf)
    """  #271 (line in Coconut source)

    __slots__ = ()  #267 (line in Coconut source)
    _coconut_is_data = True  #267 (line in Coconut source)
    __match_args__ = ('io',)  #267 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #267 (line in Coconut source)
    def __eq__(self, other):  #267 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #267 (line in Coconut source)
    def __hash__(self):  #267 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #267 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #267 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #267 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (io,) = _coconut.data_field_getters(1)  #267 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #267 (line in Coconut source)

    @_coconut_tco  #273 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #273 (line in Coconut source)
        if (defines)(example, "__liftIO__"):  #274 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__liftIO__"))(self.io)  #274 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadIO", example)  #274 (line in Coconut source)


    @_coconut_tco  #276 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #276 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_partial(fmap, func))  #277 (line in Coconut source)


    @_coconut_tco  #279 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #279 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #280 (line in Coconut source)


    def __repr__(self) -> str:  #282 (line in Coconut source)
        return "liftIO(" + repr(self.io) + ")"  #282 (line in Coconut source)



@_coconut_tco  #285 (line in Coconut source)
def lift(m: T.Any) -> T.Any:  #285 (line in Coconut source)
    """
    lift :: (MonadTrans t, Monad m) => m a -> t m a
    -- lift is overridden by the static __lift__ method of monad transformers
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(Lift)(m)  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift)  #285 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def liftIO(io: T.Any) -> T.Any:  #293 (line in Coconut source)
    """
    liftIO :: MonadIO m => IO a -> m a
    -- liftIO is overridden by the static __liftIO__ method (which IO and
    --  the monad transformers define)
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(LiftIO)(io)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIO)  #293 (line in Coconut source)


class Mempty(_coconut.collections.namedtuple("Mempty", ()), Polymorphic):  #302 (line in Coconut source)
    """
    mempty before it knows what Monoid it's in;
    resolved using the __mempty__ method (see asTypeOf)
    """  #306 (line in Coconut source)

    __slots__ = ()  #302 (line in Coconut source)
    _coconut_is_data = True  #302 (line in Coconut source)
    __match_args__ = ()  #302 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #302 (line in Coconut source)
    def __eq__(self, other):  #302 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #302 (line in Coconut source)
    def __hash__(self):  #302 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #302 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #302 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #302 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #302 (line in Coconut source)

    @_coconut_tco  #308 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #308 (line in Coconut source)
        return _coconut_tail_call_of(mempty_as)(example)  #309 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> T.Any:  #311 (line in Coconut source)
        return other  #311 (line in Coconut source)


    def __repr__(self) -> str:  #313 (line in Coconut source)
        return "mempty"  #313 (line in Coconut source)



class Empty(_coconut.collections.namedtuple("Empty", ()), Polymorphic):  #316 (line in Coconut source)
    """
    empty before it knows what Alternative it's in;
    resolved using the __empty__ method (see asTypeOf)
    """  #320 (line in Coconut source)

    __slots__ = ()  #316 (line in Coconut source)
    _coconut_is_data = True  #316 (line in Coconut source)
    __match_args__ = ()  #316 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #316 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #316 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #316 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #316 (line in Coconut source)
    def __eq__(self, other):  #316 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #316 (line in Coconut source)
    def __hash__(self):  #316 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #316 (line in Coconut source)
    if not TYPE_CHECKING:  #316 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #316 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #316 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #316 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #316 (line in Coconut source)

    @_coconut_tco  #322 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #322 (line in Coconut source)
        return _coconut_tail_call_of(empty_as)(example)  #323 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #325 (line in Coconut source)
        return self  #325 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #327 (line in Coconut source)
        return self  #327 (line in Coconut source)


    def __alt__(self, other: T.Any) -> T.Any:  #329 (line in Coconut source)
        return other  #329 (line in Coconut source)


    def __repr__(self) -> str:  #331 (line in Coconut source)
        return "empty"  #331 (line in Coconut source)


#: mempty :: Monoid a => a

mempty: T.Any = Mempty()  #335 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #335 (line in Coconut source)

#: empty :: Alternative f => f a
empty: T.Any = Empty()  #338 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #338 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def pure(x: T.Any) -> T.Any:  #341 (line in Coconut source)
    """
    pure :: Applicative f => a -> f a
    -- pure is overridden by the __pure__ method;
    --  until it meets a value of a concrete Applicative,
    --  pure(x) is a placeholder that acts like any Applicative
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(Pure)(x)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure)  #341 (line in Coconut source)


return_ = pure  #351 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def fail(msg: str) -> T.Any:  #354 (line in Coconut source)
    """
    fail :: MonadFail m => String -> m a
    -- fail is overridden by the __fail__ method
    """  #358 (line in Coconut source)
    return _coconut_tail_call_of(Fail)(msg)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail)  #354 (line in Coconut source)


_RESOLUTION_LIMIT = 8  #362 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def _resolve(x: T.Any, y: T.Any, depth: int=0) -> T.Any:  #365 (line in Coconut source)
    while True:  #365 (line in Coconut source)
        if depth < _RESOLUTION_LIMIT and (isinstance)(x, Polymorphic) and not (isinstance)(y, Polymorphic):  #366 (line in Coconut source)
            try:  #367 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #367 (line in Coconut source)
            except _coconut.NameError:  #367 (line in Coconut source)
                _coconut_tre_check_0 = False  #367 (line in Coconut source)
            if _coconut_tre_check_0:  #367 (line in Coconut source)
                (x, y, depth,) = (x.resolve_as(y), y, depth + 1,)  #367 (line in Coconut source)
                continue  #367 (line in Coconut source)
            else:  #367 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.resolve_as(y), y, depth + 1)  #367 (line in Coconut source)

        return x  #368 (line in Coconut source)
        return None  #365 (line in Coconut source)


_coconut_recursive_func_0 = _resolve  #365 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve)  #365 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #371 (line in Coconut source)

@_coconut_tco  #371 (line in Coconut source)
def asTypeOf(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #371 (line in Coconut source)
    """
    asTypeOf :: a -> a -> a
    -- asTypeOf(x, y) is x, but with the placeholders pure(...), fail(...),
    --  mempty, and empty resolved to the type of y
    """  #376 (line in Coconut source)
    return _coconut_tail_call_of(_resolve)(x, y)  #377 (line in Coconut source)


# Functor:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTypeOf)  #371 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #383 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #383 (line in Coconut source)
class SupportsFmap(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #383 (line in Coconut source)
    """Anything with an __fmap__ method."""  #384 (line in Coconut source)
    def __fmap__(self, func: _coconut_typevar_F_0, /) -> _coconut_typevar_R_0:  #385 (line in Coconut source)
        return bot  #385 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #385 (line in Coconut source)

if TYPE_CHECKING:  #388 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #388 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #388 (line in Coconut source)
    _coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #388 (line in Coconut source)
    _coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #388 (line in Coconut source)
    @_coconut.typing.overload  #388 (line in Coconut source)
    @_coconut_tco  #388 (line in Coconut source)
    def fmap(func: _coconut_typevar_F_1, obj: SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #388 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #388 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #388 (line in Coconut source)
    @_coconut.typing.overload  #388 (line in Coconut source)
    @_coconut_tco  #388 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0], obj: _coconut.typing.Sequence[_coconut_typevar_A_2]) -> _coconut.typing.Sequence[_coconut_typevar_B_0]:  #388 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #388 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #388 (line in Coconut source)
    @_coconut.typing.overload  #388 (line in Coconut source)
    @_coconut_tco  #388 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[str], str], obj: str) -> str:  #388 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #388 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #388 (line in Coconut source)
    @_coconut.typing.overload  #388 (line in Coconut source)
    @_coconut_tco  #388 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0], obj: T.Tuple[_coconut_typevar_A_2, ...]) -> T.Tuple[_coconut_typevar_B_0, ...]:  #388 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #388 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #388 (line in Coconut source)
    @_coconut.typing.overload  #388 (line in Coconut source)
    @_coconut_tco  #388 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0], obj: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #388 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #388 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #388 (line in Coconut source)
    @_coconut.typing.overload  #388 (line in Coconut source)
    @_coconut_tco  #388 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0], obj: _coconut.typing.Callable[..., _coconut_typevar_A_2]) -> _coconut.typing.Callable[..., _coconut_typevar_B_0]:  #388 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #388 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #388 (line in Coconut source)
    @_coconut.typing.overload  #388 (line in Coconut source)
    @_coconut_tco  #388 (line in Coconut source)
    def fmap(func: T.Any, obj: T.Any) -> T.Any:  #388 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #388 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #388 (line in Coconut source)
    @_coconut_tco  #388 (line in Coconut source)
    def fmap(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #388 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #388 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #388 (line in Coconut source)
else:  #388 (line in Coconut source)
    @_coconut_tco  #388 (line in Coconut source)
    @_coconut_mark_as_match  #393 (line in Coconut source)
    def fmap(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #388 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #388 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #388 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #388 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #388 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #388 (line in Coconut source)
        if TYPE_CHECKING:  #388 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #388 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #388 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #388 (line in Coconut source)
        if not _coconut_match_check_5:  #401 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #401 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #401 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #401 (line in Coconut source)
            if TYPE_CHECKING:  #401 (line in Coconut source)
                func = _coconut_sentinel  #401 (line in Coconut source)
                obj = _coconut_sentinel  #401 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #401 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #401 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #401 (line in Coconut source)
                if (declares)(_coconut_match_temp_42, "__fmap__"):  #401 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_41  #401 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_42  #401 (line in Coconut source)
                    if not _coconut_match_kwargs:  #401 (line in Coconut source)
                        _coconut_match_check_5 = True  #401 (line in Coconut source)
            if _coconut_match_check_5:  #401 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #401 (line in Coconut source)
                    func = _coconut_match_set_name_func  #401 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #401 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #401 (line in Coconut source)

            if _coconut_match_check_5:  #401 (line in Coconut source)

                    return _coconut_tail_call_of(method(obj, "__fmap__"))(func)  #401 (line in Coconut source)

        if not _coconut_match_check_5:  #402 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #402 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #402 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #402 (line in Coconut source)
            if TYPE_CHECKING:  #402 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #402 (line in Coconut source)
                func = _coconut_sentinel  #402 (line in Coconut source)
                obj = _coconut_sentinel  #402 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #402 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #402 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #402 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_44):  #402 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_43  #402 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_44  #402 (line in Coconut source)
                    if not _coconut_match_kwargs:  #402 (line in Coconut source)
                        _coconut_match_check_5 = True  #402 (line in Coconut source)
            if _coconut_match_check_5:  #402 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #402 (line in Coconut source)
                    func = _coconut_match_set_name_func  #402 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #402 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #402 (line in Coconut source)
            if _coconut_match_check_5 and not (not (defines)(obj, "__fmap__")):  #402 (line in Coconut source)
                _coconut_match_check_5 = False  #402 (line in Coconut source)
# (a String is a list of Chars, so this gives back a str only for Char results,
            if _coconut_match_check_5:  #402 (line in Coconut source)

                    if TYPE_CHECKING:  #402 (line in Coconut source)
                        assert not (defines)(obj, "__fmap__")  #402 (line in Coconut source)
                    return _coconut_forward_compose(obj, func)  #402 (line in Coconut source)

#  where Coconut's fmap would join longer strs or raise on anything else)

        if not _coconut_match_check_5:  #405 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #405 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #405 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #405 (line in Coconut source)
            if TYPE_CHECKING:  #405 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #405 (line in Coconut source)
                func = _coconut_sentinel  #405 (line in Coconut source)
                obj = _coconut_sentinel  #405 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #405 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #405 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #405 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_46, (str, bytes, bytearray)):  #405 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_45  #405 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_46  #405 (line in Coconut source)
                    if not _coconut_match_kwargs:  #405 (line in Coconut source)
                        _coconut_match_check_5 = True  #405 (line in Coconut source)
            if _coconut_match_check_5:  #405 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #405 (line in Coconut source)
                    func = _coconut_match_set_name_func  #405 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #405 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #405 (line in Coconut source)
# (Coconut's fmap maps a Mapping's items and rebuilds it; Haskell's maps its values)
            if _coconut_match_check_5:  #405 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(obj, map(func, obj))  #405 (line in Coconut source)


        if not _coconut_match_check_5:  #407 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #407 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #407 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #407 (line in Coconut source)
            if TYPE_CHECKING:  #407 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #407 (line in Coconut source)
                func = _coconut_sentinel  #407 (line in Coconut source)
                obj = _coconut_sentinel  #407 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #407 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #407 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #407 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_48, _Mapping):  #407 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_47  #407 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_48  #407 (line in Coconut source)
                    if not _coconut_match_kwargs:  #407 (line in Coconut source)
                        _coconut_match_check_5 = True  #407 (line in Coconut source)
            if _coconut_match_check_5:  #407 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #407 (line in Coconut source)
                    func = _coconut_match_set_name_func  #407 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #407 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #407 (line in Coconut source)
            if _coconut_match_check_5 and not (not (defines)(obj, "__fmap__")):  #407 (line in Coconut source)
                _coconut_match_check_5 = False  #407 (line in Coconut source)

            if _coconut_match_check_5:  #407 (line in Coconut source)

                    if TYPE_CHECKING:  #407 (line in Coconut source)
                        assert not (defines)(obj, "__fmap__")  #407 (line in Coconut source)
                    if TYPE_CHECKING:  #408 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #408 (line in Coconut source)
                    else:  #408 (line in Coconut source)
                        @_coconut_mark_as_match  #408 (line in Coconut source)
                        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #408 (line in Coconut source)
                            _coconut_match_check_6 = False  #408 (line in Coconut source)
                            _coconut_match_temp_49 = False  #408 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_sentinel  #408 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_sentinel  #408 (line in Coconut source)
                            if TYPE_CHECKING:  #408 (line in Coconut source)
                                k = _coconut_sentinel  #408 (line in Coconut source)
                                v = _coconut_sentinel  #408 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #408 (line in Coconut source)
                            if _coconut_match_first_arg is not _coconut_sentinel:  #408 (line in Coconut source)
                                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #408 (line in Coconut source)
                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #408 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #408 (line in Coconut source)
                                _coconut_match_temp_50 = _coconut_match_args[0]  #408 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_50, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_50, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_50) == 2):  #408 (line in Coconut source)
                                    _coconut_match_temp_49 = _coconut.isinstance(_coconut_match_temp_50, _coconut.str_like_types)  #408 (line in Coconut source)
                                    _coconut_match_set_name_k = _coconut_match_temp_50[0]  #408 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_50[1]  #408 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #408 (line in Coconut source)
                                        _coconut_match_check_6 = True  #408 (line in Coconut source)
                            if _coconut_match_check_6:  #408 (line in Coconut source)
                                if _coconut_match_set_name_k is not _coconut_sentinel:  #408 (line in Coconut source)
                                    k = _coconut_match_set_name_k  #408 (line in Coconut source)
                                if _coconut_match_set_name_v is not _coconut_sentinel:  #408 (line in Coconut source)
                                    v = _coconut_match_set_name_v  #408 (line in Coconut source)
                            if _coconut_match_check_6 and (_coconut_match_temp_49):  #408 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, obj `isinstance` _Mapping if not obj `defines` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #408 (line in Coconut source)
                            if _coconut_match_check_6 is False:  #408 (line in Coconut source)
                                raise _coconut_FunctionMatchError('case(func, obj `isinstance` _Mapping if not obj `defines` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)', _coconut_match_args)  #408 (line in Coconut source)
                            return (k, func(v))  #408 (line in Coconut source)

                    return _coconut_tail_call_of(_builtin_fmap)((((lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), obj)  #407 (line in Coconut source)

        if not _coconut_match_check_5:  #408 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #408 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #408 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #408 (line in Coconut source)
            if TYPE_CHECKING:  #408 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #408 (line in Coconut source)
                func = _coconut_sentinel  #408 (line in Coconut source)
                obj = _coconut_sentinel  #408 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #408 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #408 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #408 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_51  #408 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_52  #408 (line in Coconut source)
                if not _coconut_match_kwargs:  #408 (line in Coconut source)
                    _coconut_match_check_5 = True  #408 (line in Coconut source)
            if _coconut_match_check_5:  #408 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #408 (line in Coconut source)
                    func = _coconut_match_set_name_func  #408 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #408 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #408 (line in Coconut source)

            if _coconut_match_check_5:  #408 (line in Coconut source)

                    return _coconut_tail_call_of(_builtin_fmap)(func, obj)  #408 (line in Coconut source)



        if _coconut_match_check_5 is False:  #388 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\fmap[A, B, R, F]:', _coconut_match_args)  #388 (line in Coconut source)




def fmapConst(x: T.Any, obj: T.Any) -> T.Any:  #411 (line in Coconut source)
    """
    fmapConst :: Functor f => a -> f b -> f a
    fmapConst = (<$)
    """  #415 (line in Coconut source)
    return fmap(const(x), obj)  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConst)  #411 (line in Coconut source)


def fmapFlipped(obj: T.Any, func: T.Any) -> T.Any:  #419 (line in Coconut source)
    """
    import Data.Functor
    fmapFlipped :: Functor f => f a -> (a -> b) -> f b
    fmapFlipped = (<&>)
    """  #424 (line in Coconut source)
    return fmap(func, obj)  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapFlipped)  #419 (line in Coconut source)


@_coconut_tco  #428 (line in Coconut source)
def fmapConstFlipped(obj: T.Any, x: T.Any) -> T.Any:  #428 (line in Coconut source)
    """
    import Data.Functor
    fmapConstFlipped :: Functor f => f a -> b -> f b
    fmapConstFlipped = ($>)
    """  #433 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)(x, obj)  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConstFlipped)  #428 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def void(obj: T.Any) -> T.Any:  #437 (line in Coconut source)
    """
    import Data.Functor
    void :: Functor f => f a -> f ()
    """  #441 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)((), obj)  #442 (line in Coconut source)


# Applicative:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(void)  #437 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def ap(fs: T.Any, xs: T.Any) -> T.Any:  #448 (line in Coconut source)
    """
    ap :: Applicative f => f (a -> b) -> f a -> f b
    ap = (<*>)
    -- ap is overridden by the __ap__ method;
    --  the default implementation uses bind and fmap
    """  #454 (line in Coconut source)
    resolved_fs = (asTypeOf)(fs, xs)  #455 (line in Coconut source)
    resolved_xs = (asTypeOf)(xs, resolved_fs)  #456 (line in Coconut source)
    if (defines)(resolved_fs, "__ap__"):  #457 (line in Coconut source)
        return _coconut_tail_call_of(method(resolved_fs, "__ap__"))(resolved_xs)  #458 (line in Coconut source)
    return _coconut_tail_call_of((bind))(resolved_fs, (lambda f: fmap(f, resolved_xs)))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap)  #448 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #462 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #462 (line in Coconut source)

def liftA(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_1], xs: T.Any) -> T.Any:  #462 (line in Coconut source)
    """
    liftA :: Applicative f => (a -> b) -> f a -> f b
    """  #465 (line in Coconut source)
    return fmap(func, xs)  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA)  #462 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #469 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #469 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #469 (line in Coconut source)

@_coconut_tco  #469 (line in Coconut source)
def liftA2(func: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_B_2], _coconut_typevar_C_0], xs: T.Any, ys: T.Any) -> T.Any:  #469 (line in Coconut source)
    """
    liftA2 :: Applicative f => (a -> b -> c) -> f a -> f b -> f c
    -- func should be a two-argument (uncurried) function
    """  #473 (line in Coconut source)
    return _coconut_tail_call_of((ap))(fmap(_coconut_partial(_coconut_partial, func), xs), ys)  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2)  #469 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #477 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #477 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #477 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #477 (line in Coconut source)

@_coconut_tco  #477 (line in Coconut source)
def liftA3(func: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_B_3, _coconut_typevar_C_1], _coconut_typevar_D_0], xs: T.Any, ys: T.Any, zs: T.Any) -> T.Any:  #477 (line in Coconut source)
    """
    liftA3 :: Applicative f => (a -> b -> c -> d) -> f a -> f b -> f c -> f d
    """  #480 (line in Coconut source)
    return _coconut_tail_call_of((ap))((ap)(fmap(lambda x: lambda y: lambda z: func(x, y, z), xs), ys), zs)  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA3)  #477 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def seqAr(xs: T.Any, ys: T.Any) -> T.Any:  #484 (line in Coconut source)
    """
    seqAr :: Applicative f => f a -> f b -> f b
    seqAr = (*>)
    """  #488 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda _, y: y, xs, ys)  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAr)  #484 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def seqAl(xs: T.Any, ys: T.Any) -> T.Any:  #492 (line in Coconut source)
    """
    seqAl :: Applicative f => f a -> f b -> f a
    seqAl = (<*)
    """  #496 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda x, _: x, xs, ys)  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAl)  #492 (line in Coconut source)


@_coconut_tco  #500 (line in Coconut source)
def _apply_to(x: T.Any, f: T.Any) -> T.Any:  #500 (line in Coconut source)
    return _coconut_tail_call_of(f)(x)  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_to)  #500 (line in Coconut source)


@_coconut_tco  #503 (line in Coconut source)
def apFlipped(xs: T.Any, fs: T.Any) -> T.Any:  #503 (line in Coconut source)
    """
    apFlipped :: Applicative f => f a -> f (a -> b) -> f b
    apFlipped = (<**>)
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(_apply_to, xs, fs)  #508 (line in Coconut source)


# Monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apFlipped)  #503 (line in Coconut source)


_coconut_typevar_F_2 = _coconut.typing.TypeVar("_coconut_typevar_F_2", infer_variance=True)  #514 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #514 (line in Coconut source)
class SupportsBind(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_2, _coconut_typevar_R_2]):  #514 (line in Coconut source)
    """Anything with a __bind__ method."""  #515 (line in Coconut source)
    def __bind__(self, func: _coconut_typevar_F_2, /) -> _coconut_typevar_R_2:  #516 (line in Coconut source)
        return bot  #516 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #516 (line in Coconut source)

def _flat_items(m: T.Any, func: T.Any) -> T.Iterator[T.Any]:  #519 (line in Coconut source)
    return (y for x in m for y in (_foldable_items)(((asTypeOf)(func(x), m))))  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat_items)  #519 (line in Coconut source)


@_coconut_tco  #523 (line in Coconut source)
def _foldable_items(xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #523 (line in Coconut source)
    if (defines)(xs, "__toList__"):  #524 (line in Coconut source)
        return _coconut_tail_call_of(method(xs, "__toList__"))()  #524 (line in Coconut source)
    return xs  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldable_items)  #523 (line in Coconut source)


def _is_polymorphic_monad(m: T.Any) -> bool:  #527 (line in Coconut source)
    return (isinstance)(m, Polymorphic) and (defines)(m, "__bind__")  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_polymorphic_monad)  #527 (line in Coconut source)


if TYPE_CHECKING:  #531 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #531 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #531 (line in Coconut source)
    _coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #531 (line in Coconut source)
    _coconut_typevar_F_3 = _coconut.typing.TypeVar("_coconut_typevar_F_3", infer_variance=True)  #531 (line in Coconut source)
    @_coconut.typing.overload  #531 (line in Coconut source)
    @_coconut_tco  #531 (line in Coconut source)
    def bind(m: SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], func: _coconut_typevar_F_3) -> _coconut_typevar_R_3:  #531 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #531 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #531 (line in Coconut source)
    @_coconut.typing.overload  #531 (line in Coconut source)
    @_coconut_tco  #531 (line in Coconut source)
    def bind(m: _coconut.typing.Sequence[_coconut_typevar_A_6], func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut.typing.Sequence[_coconut_typevar_B_4]]) -> _coconut.typing.Sequence[_coconut_typevar_B_4]:  #531 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #531 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #531 (line in Coconut source)
    @_coconut.typing.overload  #531 (line in Coconut source)
    @_coconut_tco  #531 (line in Coconut source)
    def bind(m: T.Tuple[_coconut_typevar_A_6, ...], func: _coconut.typing.Callable[[_coconut_typevar_A_6], T.Tuple[_coconut_typevar_B_4, ...]]) -> T.Tuple[_coconut_typevar_B_4, ...]:  #531 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #531 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #531 (line in Coconut source)
    @_coconut.typing.overload  #531 (line in Coconut source)
    @_coconut_tco  #531 (line in Coconut source)
    def bind(m: T.Any, func: T.Any) -> T.Any:  #531 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #531 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #531 (line in Coconut source)
    @_coconut_tco  #531 (line in Coconut source)
    def bind(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #531 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #531 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #531 (line in Coconut source)
else:  #531 (line in Coconut source)
    @_coconut_tco  #531 (line in Coconut source)
    @_coconut_mark_as_match  #538 (line in Coconut source)
    def bind(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #531 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #531 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #531 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #531 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #531 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #531 (line in Coconut source)
        if TYPE_CHECKING:  #531 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #531 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #531 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #531 (line in Coconut source)
        if not _coconut_match_check_7:  #543 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #543 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #543 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #543 (line in Coconut source)
            if TYPE_CHECKING:  #543 (line in Coconut source)
                m = _coconut_sentinel  #543 (line in Coconut source)
                func = _coconut_sentinel  #543 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #543 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #543 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #543 (line in Coconut source)
                if (_is_polymorphic_monad)(_coconut_match_temp_53):  #543 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_53  #543 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_54  #543 (line in Coconut source)
                    if not _coconut_match_kwargs:  #543 (line in Coconut source)
                        _coconut_match_check_7 = True  #543 (line in Coconut source)
            if _coconut_match_check_7:  #543 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #543 (line in Coconut source)
                    m = _coconut_match_set_name_m  #543 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #543 (line in Coconut source)
                    func = _coconut_match_set_name_func  #543 (line in Coconut source)
# (the other cases resolve func's placeholders, like pure(x), against m)
            if _coconut_match_check_7:  #543 (line in Coconut source)

                    return _coconut_tail_call_of(method(m, "__bind__"))(func)  #543 (line in Coconut source)


        if not _coconut_match_check_7:  #545 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #545 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #545 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #545 (line in Coconut source)
            if TYPE_CHECKING:  #545 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #545 (line in Coconut source)
                m = _coconut_sentinel  #545 (line in Coconut source)
                func = _coconut_sentinel  #545 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #545 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #545 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #545 (line in Coconut source)
                if (defines)(_coconut_match_temp_55, "__bind__"):  #545 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_55  #545 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_56  #545 (line in Coconut source)
                    if not _coconut_match_kwargs:  #545 (line in Coconut source)
                        _coconut_match_check_7 = True  #545 (line in Coconut source)
            if _coconut_match_check_7:  #545 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #545 (line in Coconut source)
                    m = _coconut_match_set_name_m  #545 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #545 (line in Coconut source)
                    func = _coconut_match_set_name_func  #545 (line in Coconut source)

            if _coconut_match_check_7:  #545 (line in Coconut source)

                    return _coconut_tail_call_of(method(m, "__bind__"))(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)))  #545 (line in Coconut source)

        if not _coconut_match_check_7:  #546 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #546 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #546 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #546 (line in Coconut source)
            if TYPE_CHECKING:  #546 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #546 (line in Coconut source)
                m = _coconut_sentinel  #546 (line in Coconut source)
                func = _coconut_sentinel  #546 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #546 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #546 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #546 (line in Coconut source)
                if (defines)(_coconut_match_temp_57, "__join__"):  #546 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_57  #546 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_58  #546 (line in Coconut source)
                    if not _coconut_match_kwargs:  #546 (line in Coconut source)
                        _coconut_match_check_7 = True  #546 (line in Coconut source)
            if _coconut_match_check_7:  #546 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #546 (line in Coconut source)
                    m = _coconut_match_set_name_m  #546 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #546 (line in Coconut source)
                    func = _coconut_match_set_name_func  #546 (line in Coconut source)

            if _coconut_match_check_7:  #546 (line in Coconut source)

                    return _coconut_tail_call_of(method(fmap(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)), m), "__join__"))()  #546 (line in Coconut source)

        if not _coconut_match_check_7:  #547 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #547 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #547 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #547 (line in Coconut source)
            if TYPE_CHECKING:  #547 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #547 (line in Coconut source)
                m = _coconut_sentinel  #547 (line in Coconut source)
                func = _coconut_sentinel  #547 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #547 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #547 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #547 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_59):  #547 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_59  #547 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_60  #547 (line in Coconut source)
                    if not _coconut_match_kwargs:  #547 (line in Coconut source)
                        _coconut_match_check_7 = True  #547 (line in Coconut source)
            if _coconut_match_check_7:  #547 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #547 (line in Coconut source)
                    m = _coconut_match_set_name_m  #547 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #547 (line in Coconut source)
                    func = _coconut_match_set_name_func  #547 (line in Coconut source)

            if _coconut_match_check_7:  #547 (line in Coconut source)

                    return _coconut_tail_call_of(m.and_then)(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)))  #547 (line in Coconut source)

        if not _coconut_match_check_7:  #548 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #548 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #548 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #548 (line in Coconut source)
            if TYPE_CHECKING:  #548 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #548 (line in Coconut source)
                m = _coconut_sentinel  #548 (line in Coconut source)
                func = _coconut_sentinel  #548 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #548 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #548 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #548 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_61):  #548 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_61  #548 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_62  #548 (line in Coconut source)
                    if not _coconut_match_kwargs:  #548 (line in Coconut source)
                        _coconut_match_check_7 = True  #548 (line in Coconut source)
            if _coconut_match_check_7:  #548 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #548 (line in Coconut source)
                    m = _coconut_match_set_name_m  #548 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #548 (line in Coconut source)
                    func = _coconut_match_set_name_func  #548 (line in Coconut source)

            if _coconut_match_check_7:  #548 (line in Coconut source)

                    return lambda r: func(m(r))(r)  #548 (line in Coconut source)

        if not _coconut_match_check_7:  #549 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #549 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #549 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #549 (line in Coconut source)
            if TYPE_CHECKING:  #549 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #549 (line in Coconut source)
                m = _coconut_sentinel  #549 (line in Coconut source)
                func = _coconut_sentinel  #549 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #549 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #549 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #549 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_63, _Iterator):  #549 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_63  #549 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_64  #549 (line in Coconut source)
                    if not _coconut_match_kwargs:  #549 (line in Coconut source)
                        _coconut_match_check_7 = True  #549 (line in Coconut source)
            if _coconut_match_check_7:  #549 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #549 (line in Coconut source)
                    m = _coconut_match_set_name_m  #549 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #549 (line in Coconut source)
                    func = _coconut_match_set_name_func  #549 (line in Coconut source)

            if _coconut_match_check_7:  #549 (line in Coconut source)

                    return _coconut_tail_call_of(_flat_items)(m, func)  #549 (line in Coconut source)

        if not _coconut_match_check_7:  #550 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #550 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #550 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #550 (line in Coconut source)
            if TYPE_CHECKING:  #550 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #550 (line in Coconut source)
                m = _coconut_sentinel  #550 (line in Coconut source)
                func = _coconut_sentinel  #550 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #550 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #550 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #550 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_65, _Iterable):  #550 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_65  #550 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_66  #550 (line in Coconut source)
                    if not _coconut_match_kwargs:  #550 (line in Coconut source)
                        _coconut_match_check_7 = True  #550 (line in Coconut source)
            if _coconut_match_check_7:  #550 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #550 (line in Coconut source)
                    m = _coconut_match_set_name_m  #550 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #550 (line in Coconut source)
                    func = _coconut_match_set_name_func  #550 (line in Coconut source)

            if _coconut_match_check_7:  #550 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(m, _flat_items(m, func))  #550 (line in Coconut source)

        if not _coconut_match_check_7:  #551 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #551 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #551 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #551 (line in Coconut source)
            if TYPE_CHECKING:  #551 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #551 (line in Coconut source)
                m = _coconut_sentinel  #551 (line in Coconut source)
                func = _coconut_sentinel  #551 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #551 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #551 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #551 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_67  #551 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_68  #551 (line in Coconut source)
                if not _coconut_match_kwargs:  #551 (line in Coconut source)
                    _coconut_match_check_7 = True  #551 (line in Coconut source)
            if _coconut_match_check_7:  #551 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #551 (line in Coconut source)
                    m = _coconut_match_set_name_m  #551 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #551 (line in Coconut source)
                    func = _coconut_match_set_name_func  #551 (line in Coconut source)

            if _coconut_match_check_7:  #551 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Monad", m)  #551 (line in Coconut source)



        if _coconut_match_check_7 is False:  #531 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bind[A, B, R, F]:', _coconut_match_args)  #531 (line in Coconut source)




@_coconut_tco  #554 (line in Coconut source)
def bindFrom(func: T.Any, m: T.Any) -> T.Any:  #554 (line in Coconut source)
    """
    bindFrom :: Monad m => (a -> m b) -> m a -> m b
    bindFrom = (=<<)
    """  #558 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, func)  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindFrom)  #554 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #562 (line in Coconut source)

@_coconut_tco  #562 (line in Coconut source)
def seqM(m1: T.Any, m2: _coconut_typevar_M_0) -> _coconut_typevar_M_0:  #562 (line in Coconut source)
    """
    seqM :: Monad m => m a -> m b -> m b
    seqM = (>>)
    """  #566 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda _: m2))  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqM)  #562 (line in Coconut source)


@_coconut_tco  #570 (line in Coconut source)
def join(mm: T.Any) -> T.Any:  #570 (line in Coconut source)
    """
    join :: Monad m => m (m a) -> m a
    -- join is overridden by the __join__ method, if there is one,
    --  and is otherwise bind(mm, id)
    """  #575 (line in Coconut source)
    if (defines)(mm, "__join__") and not (defines)(mm, "__bind__"):  #576 (line in Coconut source)
        return _coconut_tail_call_of(method(mm, "__join__"))()  #576 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mm, ident)  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #570 (line in Coconut source)


def kleisli(f: T.Any, g: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #579 (line in Coconut source)
    """
    kleisli :: Monad m => (a -> m b) -> (b -> m c) -> a -> m c
    kleisli = (>=>)
    """  #583 (line in Coconut source)
    return lambda *args, **kwargs: (bind)(f(*args, **kwargs), g)  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisli)  #579 (line in Coconut source)


@_coconut_tco  #587 (line in Coconut source)
def kleisliFrom(g: T.Any, f: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #587 (line in Coconut source)
    """
    kleisliFrom :: Monad m => (b -> m c) -> (a -> m b) -> a -> m c
    kleisliFrom = (<=<)
    """  #591 (line in Coconut source)
    return _coconut_tail_call_of(kleisli)(f, g)  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisliFrom)  #587 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #595 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #595 (line in Coconut source)

@_coconut_tco  #595 (line in Coconut source)
def liftM(func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut_typevar_B_5], m: T.Any) -> T.Any:  #595 (line in Coconut source)
    """
    liftM :: Monad m => (a1 -> r) -> m a1 -> m r
    """  #598 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda x: pure(func(x))))  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM)  #595 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #602 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #602 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #602 (line in Coconut source)

@_coconut_tco  #602 (line in Coconut source)
def liftM2(func: _coconut.typing.Callable[[_coconut_typevar_A_8, _coconut_typevar_B_6], _coconut_typevar_C_2], m1: T.Any, m2: T.Any) -> T.Any:  #602 (line in Coconut source)
    """
    liftM2 :: Monad m => (a1 -> a2 -> r) -> m a1 -> m a2 -> m r
    """  #605 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda x: (bind)(m2, (lambda y: pure(func(x, y))))))  #606 (line in Coconut source)


# Semigroup and Monoid:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM2)  #602 (line in Coconut source)


if TYPE_CHECKING:  #612 (line in Coconut source)
    @_coconut_tco  #612 (line in Coconut source)
    def _mappend(x: T.Any, y: T.Any) -> T.Any:  #612 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #612 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #612 (line in Coconut source)
else:  #612 (line in Coconut source)
    @_coconut_tco  #612 (line in Coconut source)
    @_coconut_mark_as_match  #613 (line in Coconut source)
    def _mappend(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #612 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #612 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #612 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #612 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #612 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #612 (line in Coconut source)
        if TYPE_CHECKING:  #612 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #612 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #612 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #612 (line in Coconut source)
        if not _coconut_match_check_8:  #615 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #615 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #615 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #615 (line in Coconut source)
            if TYPE_CHECKING:  #615 (line in Coconut source)
                x = _coconut_sentinel  #615 (line in Coconut source)
                y = _coconut_sentinel  #615 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #615 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #615 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #615 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_69  #615 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_70  #615 (line in Coconut source)
                if not _coconut_match_kwargs:  #615 (line in Coconut source)
                    _coconut_match_check_8 = True  #615 (line in Coconut source)
            if _coconut_match_check_8:  #615 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #615 (line in Coconut source)
                    x = _coconut_match_set_name_x  #615 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #615 (line in Coconut source)
                    y = _coconut_match_set_name_y  #615 (line in Coconut source)
            if _coconut_match_check_8 and not ((defines)(x, "__mappend__")):  #615 (line in Coconut source)
                _coconut_match_check_8 = False  #615 (line in Coconut source)

            if _coconut_match_check_8:  #615 (line in Coconut source)

                    if TYPE_CHECKING:  #615 (line in Coconut source)
                        assert (defines)(x, "__mappend__")  #615 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__mappend__"))(y)  #615 (line in Coconut source)

        if not _coconut_match_check_8:  #616 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #616 (line in Coconut source)
            if TYPE_CHECKING:  #616 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #616 (line in Coconut source)
            if _coconut_match_args_len == 2:  #616 (line in Coconut source)
                if _coconut_match_args[0] is None:  #616 (line in Coconut source)
                    if not _coconut_match_kwargs:  #616 (line in Coconut source)
                        _coconut_match_check_8 = True  #616 (line in Coconut source)

            if _coconut_match_check_8:  #616 (line in Coconut source)

                    return None  #616 (line in Coconut source)

        if not _coconut_match_check_8:  #617 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #617 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #617 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #617 (line in Coconut source)
            if TYPE_CHECKING:  #617 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #617 (line in Coconut source)
                x = _coconut_sentinel  #617 (line in Coconut source)
                y = _coconut_sentinel  #617 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #617 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #617 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #617 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_71):  #617 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_71  #617 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_72  #617 (line in Coconut source)
                    if not _coconut_match_kwargs:  #617 (line in Coconut source)
                        _coconut_match_check_8 = True  #617 (line in Coconut source)
            if _coconut_match_check_8:  #617 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #617 (line in Coconut source)
                    x = _coconut_match_set_name_x  #617 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #617 (line in Coconut source)
                    y = _coconut_match_set_name_y  #617 (line in Coconut source)
            if _coconut_match_check_8 and not (len(x) == len(y)):  #617 (line in Coconut source)
                _coconut_match_check_8 = False  #617 (line in Coconut source)

            if _coconut_match_check_8:  #617 (line in Coconut source)

                    if TYPE_CHECKING:  #617 (line in Coconut source)
                        assert len(x) == len(y)  #617 (line in Coconut source)
                    return tuple((mappend(a, b) for a, b in zip(x, y)))  #617 (line in Coconut source)

        if not _coconut_match_check_8:  #618 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #618 (line in Coconut source)
            if TYPE_CHECKING:  #618 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #618 (line in Coconut source)
            if _coconut_match_args_len == 2:  #618 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_args[0]):  #618 (line in Coconut source)
                    if not _coconut_match_kwargs:  #618 (line in Coconut source)
                        _coconut_match_check_8 = True  #618 (line in Coconut source)

            if _coconut_match_check_8:  #618 (line in Coconut source)

                    raise TypeError("mappend: tuples must have the same length")  #619 (line in Coconut source)

        if not _coconut_match_check_8:  #620 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #620 (line in Coconut source)
            if TYPE_CHECKING:  #620 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #620 (line in Coconut source)
            if _coconut_match_args_len == 2:  #620 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (bool, int, float, complex)):  #620 (line in Coconut source)
                    if not _coconut_match_kwargs:  #620 (line in Coconut source)
                        _coconut_match_check_8 = True  #620 (line in Coconut source)

            if _coconut_match_check_8:  #620 (line in Coconut source)

                    raise TypeError("numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #621 (line in Coconut source)

        if not _coconut_match_check_8:  #624 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #624 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #624 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #624 (line in Coconut source)
            if TYPE_CHECKING:  #624 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #624 (line in Coconut source)
                x = _coconut_sentinel  #624 (line in Coconut source)
                y = _coconut_sentinel  #624 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #624 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #624 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #624 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_73, (str, bytes, list)):  #624 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_73  #624 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_74  #624 (line in Coconut source)
                    if not _coconut_match_kwargs:  #624 (line in Coconut source)
                        _coconut_match_check_8 = True  #624 (line in Coconut source)
            if _coconut_match_check_8:  #624 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #624 (line in Coconut source)
                    x = _coconut_match_set_name_x  #624 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #624 (line in Coconut source)
                    y = _coconut_match_set_name_y  #624 (line in Coconut source)

            if _coconut_match_check_8:  #624 (line in Coconut source)

                    return x + y  #624 (line in Coconut source)

        if not _coconut_match_check_8:  #625 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #625 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #625 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #625 (line in Coconut source)
            if TYPE_CHECKING:  #625 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #625 (line in Coconut source)
                x = _coconut_sentinel  #625 (line in Coconut source)
                y = _coconut_sentinel  #625 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #625 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #625 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #625 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_75, (set, frozenset)):  #625 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_75  #625 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_76  #625 (line in Coconut source)
                    if not _coconut_match_kwargs:  #625 (line in Coconut source)
                        _coconut_match_check_8 = True  #625 (line in Coconut source)
            if _coconut_match_check_8:  #625 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #625 (line in Coconut source)
                    x = _coconut_match_set_name_x  #625 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #625 (line in Coconut source)
                    y = _coconut_match_set_name_y  #625 (line in Coconut source)

            if _coconut_match_check_8:  #625 (line in Coconut source)

                    return x | y  #625 (line in Coconut source)

        if not _coconut_match_check_8:  #626 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #626 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #626 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #626 (line in Coconut source)
            if TYPE_CHECKING:  #626 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #626 (line in Coconut source)
                x = _coconut_sentinel  #626 (line in Coconut source)
                y = _coconut_sentinel  #626 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #626 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #626 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #626 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_77, _Mapping):  #626 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_77  #626 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_78  #626 (line in Coconut source)
                    if not _coconut_match_kwargs:  #626 (line in Coconut source)
                        _coconut_match_check_8 = True  #626 (line in Coconut source)
            if _coconut_match_check_8:  #626 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #626 (line in Coconut source)
                    x = _coconut_match_set_name_x  #626 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #626 (line in Coconut source)
                    y = _coconut_match_set_name_y  #626 (line in Coconut source)

            if _coconut_match_check_8:  #626 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(x, (flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: y.items(), lambda: x.items()))))  #626 (line in Coconut source)

        if not _coconut_match_check_8:  #627 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #627 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #627 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #627 (line in Coconut source)
            if TYPE_CHECKING:  #627 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #627 (line in Coconut source)
                f = _coconut_sentinel  #627 (line in Coconut source)
                g = _coconut_sentinel  #627 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #627 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #627 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #627 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_79):  #627 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_79  #627 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_80  #627 (line in Coconut source)
                    if not _coconut_match_kwargs:  #627 (line in Coconut source)
                        _coconut_match_check_8 = True  #627 (line in Coconut source)
            if _coconut_match_check_8:  #627 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #627 (line in Coconut source)
                    f = _coconut_match_set_name_f  #627 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #627 (line in Coconut source)
                    g = _coconut_match_set_name_g  #627 (line in Coconut source)

            if _coconut_match_check_8:  #627 (line in Coconut source)

                    return lambda *args, **kwargs: mappend(f(*args, **kwargs), g(*args, **kwargs))  #627 (line in Coconut source)

        if not _coconut_match_check_8:  #628 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #628 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #628 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #628 (line in Coconut source)
            if TYPE_CHECKING:  #628 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #628 (line in Coconut source)
                x = _coconut_sentinel  #628 (line in Coconut source)
                y = _coconut_sentinel  #628 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #628 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #628 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #628 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_81, _Iterator):  #628 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_81  #628 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_82  #628 (line in Coconut source)
                    if not _coconut_match_kwargs:  #628 (line in Coconut source)
                        _coconut_match_check_8 = True  #628 (line in Coconut source)
            if _coconut_match_check_8:  #628 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #628 (line in Coconut source)
                    x = _coconut_match_set_name_x  #628 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #628 (line in Coconut source)
                    y = _coconut_match_set_name_y  #628 (line in Coconut source)

            if _coconut_match_check_8:  #628 (line in Coconut source)

                    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #628 (line in Coconut source)

        if not _coconut_match_check_8:  #629 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #629 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #629 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #629 (line in Coconut source)
            if TYPE_CHECKING:  #629 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #629 (line in Coconut source)
                x = _coconut_sentinel  #629 (line in Coconut source)
                y = _coconut_sentinel  #629 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #629 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #629 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #629 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_83, _Iterable):  #629 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_83  #629 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_84  #629 (line in Coconut source)
                    if not _coconut_match_kwargs:  #629 (line in Coconut source)
                        _coconut_match_check_8 = True  #629 (line in Coconut source)
            if _coconut_match_check_8:  #629 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #629 (line in Coconut source)
                    x = _coconut_match_set_name_x  #629 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #629 (line in Coconut source)
                    y = _coconut_match_set_name_y  #629 (line in Coconut source)

            if _coconut_match_check_8:  #629 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #629 (line in Coconut source)

        if not _coconut_match_check_8:  #630 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #630 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #630 (line in Coconut source)
            if TYPE_CHECKING:  #630 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #630 (line in Coconut source)
                x = _coconut_sentinel  #630 (line in Coconut source)
            if (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #630 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #630 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_85  #630 (line in Coconut source)
                if not _coconut_match_kwargs:  #630 (line in Coconut source)
                    _coconut_match_check_8 = True  #630 (line in Coconut source)
            if _coconut_match_check_8:  #630 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #630 (line in Coconut source)
                    x = _coconut_match_set_name_x  #630 (line in Coconut source)

            if _coconut_match_check_8:  #630 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Semigroup", x)  #630 (line in Coconut source)



        if _coconut_match_check_8 is False:  #612 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mappend:', _coconut_match_args)  #612 (line in Coconut source)




if TYPE_CHECKING:  #633 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #633 (line in Coconut source)
    def mappend(x: _coconut_typevar_A_9, y: _coconut_typevar_A_9) -> _coconut_typevar_A_9:  #633 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #633 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #633 (line in Coconut source)
else:  #633 (line in Coconut source)
    @_coconut_mark_as_match  #633 (line in Coconut source)
    def mappend(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #633 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #633 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #633 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #633 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #633 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #633 (line in Coconut source)
        if TYPE_CHECKING:  #633 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #633 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #633 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #633 (line in Coconut source)
        if not _coconut_match_check_9:  #643 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #643 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #643 (line in Coconut source)
            if TYPE_CHECKING:  #643 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_sentinel  #643 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_sentinel  #643 (line in Coconut source)
                y = _coconut_sentinel  #643 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #643 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[0]  #643 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #643 (line in Coconut source)
                _coconut_match_temp_89 = Mempty  #643 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_88  #643 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_86, _coconut_match_temp_89)):  #643 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut.getattr(_coconut_match_temp_89, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_89, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_89)  #643 (line in Coconut source)
                    if not _coconut_match_kwargs:  #643 (line in Coconut source)
                        _coconut_match_check_9 = True  #643 (line in Coconut source)
            if _coconut_match_check_9:  #643 (line in Coconut source)
                _coconut_match_check_9 = False  #643 (line in Coconut source)
                if not _coconut_match_check_9:  #643 (line in Coconut source)
                    if _coconut_match_temp_87:  #643 (line in Coconut source)
                        if TYPE_CHECKING:  #643 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_86, Mempty)  #643 (line in Coconut source)
                        _coconut_match_temp_90 = (_coconut_tuple_len(_coconut_match_temp_86) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_86, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_86) <= _coconut.len(_coconut.getattr(_coconut_match_temp_86, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_86, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_86, i) == _coconut.getattr(_coconut_match_temp_86, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_86, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_86, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_86) == 0  #643 (line in Coconut source)
                        if _coconut_match_temp_90:  #643 (line in Coconut source)
                            _coconut_match_check_9 = True  #643 (line in Coconut source)

                if not _coconut_match_check_9 and not TYPE_CHECKING:  #643 (line in Coconut source)
                    if not _coconut_match_temp_87:  #643 (line in Coconut source)
                        _coconut_match_temp_91 = _coconut_self_match(Mempty, _coconut_match_temp_86)  #643 (line in Coconut source)
                        _coconut_match_check_9 = True  #643 (line in Coconut source)
                    if _coconut_match_check_9:  #643 (line in Coconut source)
                        _coconut_match_check_9 = False  #643 (line in Coconut source)
                        if not _coconut_match_check_9 and not TYPE_CHECKING:  #643 (line in Coconut source)
                            if _coconut_match_temp_91:  #643 (line in Coconut source)
                                _coconut_match_check_9 = True  #643 (line in Coconut source)

                        if not _coconut_match_check_9:  #643 (line in Coconut source)
                            if not _coconut_match_temp_91:  #643 (line in Coconut source)
                                _coconut_match_check_9 = True  #643 (line in Coconut source)




            if _coconut_match_check_9:  #643 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #643 (line in Coconut source)
                    y = _coconut_match_set_name_y  #643 (line in Coconut source)

            if _coconut_match_check_9:  #643 (line in Coconut source)

                    return y  #643 (line in Coconut source)

        if not _coconut_match_check_9:  #644 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[1], Mempty)):  #644 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #644 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #644 (line in Coconut source)
                if TYPE_CHECKING:  #644 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #644 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_sentinel  #644 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_sentinel  #644 (line in Coconut source)
                    x = _coconut_sentinel  #644 (line in Coconut source)
                if (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #644 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #644 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[1]  #644 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_94  #644 (line in Coconut source)
                    _coconut_match_temp_95 = Mempty  #644 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_92, _coconut_match_temp_95)):  #644 (line in Coconut source)
                        _coconut_match_temp_93 = _coconut.getattr(_coconut_match_temp_95, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_95, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_95)  #644 (line in Coconut source)
                        if not _coconut_match_kwargs:  #644 (line in Coconut source)
                            _coconut_match_check_9 = True  #644 (line in Coconut source)
                if _coconut_match_check_9:  #644 (line in Coconut source)
                    _coconut_match_check_9 = False  #644 (line in Coconut source)
                    if not _coconut_match_check_9:  #644 (line in Coconut source)
                        if _coconut_match_temp_93:  #644 (line in Coconut source)
                            if TYPE_CHECKING:  #644 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_92, Mempty)  #644 (line in Coconut source)
                            _coconut_match_temp_96 = (_coconut_tuple_len(_coconut_match_temp_92) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_92, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_92) <= _coconut.len(_coconut.getattr(_coconut_match_temp_92, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_92, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_92, i) == _coconut.getattr(_coconut_match_temp_92, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_92, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_92, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_92) == 0  #644 (line in Coconut source)
                            if _coconut_match_temp_96:  #644 (line in Coconut source)
                                _coconut_match_check_9 = True  #644 (line in Coconut source)

                    if not _coconut_match_check_9 and not TYPE_CHECKING:  #644 (line in Coconut source)
                        if not _coconut_match_temp_93:  #644 (line in Coconut source)
                            _coconut_match_temp_97 = _coconut_self_match(Mempty, _coconut_match_temp_92)  #644 (line in Coconut source)
                            _coconut_match_check_9 = True  #644 (line in Coconut source)
                        if _coconut_match_check_9:  #644 (line in Coconut source)
                            _coconut_match_check_9 = False  #644 (line in Coconut source)
                            if not _coconut_match_check_9 and not TYPE_CHECKING:  #644 (line in Coconut source)
                                if _coconut_match_temp_97:  #644 (line in Coconut source)
                                    _coconut_match_check_9 = True  #644 (line in Coconut source)

                            if not _coconut_match_check_9:  #644 (line in Coconut source)
                                if not _coconut_match_temp_97:  #644 (line in Coconut source)
                                    _coconut_match_check_9 = True  #644 (line in Coconut source)




                if _coconut_match_check_9:  #644 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #644 (line in Coconut source)
                        x = _coconut_match_set_name_x  #644 (line in Coconut source)

            if _coconut_match_check_9:  #644 (line in Coconut source)

                    return x  #644 (line in Coconut source)

        if not _coconut_match_check_9:  #645 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #645 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #645 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #645 (line in Coconut source)
            if TYPE_CHECKING:  #645 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #645 (line in Coconut source)
                x = _coconut_sentinel  #645 (line in Coconut source)
                y = _coconut_sentinel  #645 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #645 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #645 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #645 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_98  #645 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_99  #645 (line in Coconut source)
                if not _coconut_match_kwargs:  #645 (line in Coconut source)
                    _coconut_match_check_9 = True  #645 (line in Coconut source)
            if _coconut_match_check_9:  #645 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #645 (line in Coconut source)
                    x = _coconut_match_set_name_x  #645 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #645 (line in Coconut source)
                    y = _coconut_match_set_name_y  #645 (line in Coconut source)

            if _coconut_match_check_9:  #645 (line in Coconut source)

                    return (lambda rx: _mappend(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #645 (line in Coconut source)



        if _coconut_match_check_9 is False:  #633 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mappend[A]:', _coconut_match_args)  #633 (line in Coconut source)




_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #648 (line in Coconut source)

@_coconut_tco  #648 (line in Coconut source)
def mconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut_typevar_A_10:  #648 (line in Coconut source)
    """
    mconcat :: Monoid a => [a] -> a
    """  #651 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: lambda acc, x: mappend(x, acc), 2: mempty}, 3, ())))(reversed(tuple(xs)))  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #648 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #655 (line in Coconut source)

def sconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #655 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #658 (line in Coconut source)
    return reduce(mappend, xs)  #659 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #655 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #662 (line in Coconut source)

@_coconut_tco  #662 (line in Coconut source)
def stimes(n: int, x: _coconut_typevar_A_12) -> _coconut_typevar_A_12:  #662 (line in Coconut source)
    """
    stimes :: (Integral b, Semigroup a) => b -> a -> a
    """  #665 (line in Coconut source)
    if n <= 0:  #666 (line in Coconut source)
        raise ValueError("stimes: positive multiplier expected")  #667 (line in Coconut source)
    return _coconut_tail_call_of((sconcat))((x,) * n)  #668 (line in Coconut source)


# Alternative and MonadPlus:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimes)  #662 (line in Coconut source)


if TYPE_CHECKING:  #674 (line in Coconut source)
    @_coconut_tco  #674 (line in Coconut source)
    def _alt(x: T.Any, y: T.Any) -> T.Any:  #674 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #674 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #674 (line in Coconut source)
else:  #674 (line in Coconut source)
    @_coconut_tco  #674 (line in Coconut source)
    @_coconut_mark_as_match  #675 (line in Coconut source)
    def _alt(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #674 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #674 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #674 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #674 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #674 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #674 (line in Coconut source)
        if TYPE_CHECKING:  #674 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #674 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #674 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #674 (line in Coconut source)
        if not _coconut_match_check_10:  #677 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #677 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #677 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #677 (line in Coconut source)
            if TYPE_CHECKING:  #677 (line in Coconut source)
                x = _coconut_sentinel  #677 (line in Coconut source)
                y = _coconut_sentinel  #677 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #677 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #677 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #677 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_100  #677 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_101  #677 (line in Coconut source)
                if not _coconut_match_kwargs:  #677 (line in Coconut source)
                    _coconut_match_check_10 = True  #677 (line in Coconut source)
            if _coconut_match_check_10:  #677 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #677 (line in Coconut source)
                    x = _coconut_match_set_name_x  #677 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #677 (line in Coconut source)
                    y = _coconut_match_set_name_y  #677 (line in Coconut source)
            if _coconut_match_check_10 and not ((defines)(x, "__alt__")):  #677 (line in Coconut source)
                _coconut_match_check_10 = False  #677 (line in Coconut source)

            if _coconut_match_check_10:  #677 (line in Coconut source)

                    if TYPE_CHECKING:  #677 (line in Coconut source)
                        assert (defines)(x, "__alt__")  #677 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__alt__"))(y)  #677 (line in Coconut source)

        if not _coconut_match_check_10:  #678 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #678 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #678 (line in Coconut source)
            if TYPE_CHECKING:  #678 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #678 (line in Coconut source)
                y = _coconut_sentinel  #678 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #678 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (Fail, Empty)):  #678 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #678 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_102  #678 (line in Coconut source)
                    if not _coconut_match_kwargs:  #678 (line in Coconut source)
                        _coconut_match_check_10 = True  #678 (line in Coconut source)
            if _coconut_match_check_10:  #678 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #678 (line in Coconut source)
                    y = _coconut_match_set_name_y  #678 (line in Coconut source)

            if _coconut_match_check_10:  #678 (line in Coconut source)

                    return y  #678 (line in Coconut source)

        if not _coconut_match_check_10:  #679 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #679 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #679 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #679 (line in Coconut source)
            if TYPE_CHECKING:  #679 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #679 (line in Coconut source)
                x = _coconut_sentinel  #679 (line in Coconut source)
                y = _coconut_sentinel  #679 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #679 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #679 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #679 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_103, (str, bytes, list, tuple)):  #679 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_103  #679 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_104  #679 (line in Coconut source)
                    if not _coconut_match_kwargs:  #679 (line in Coconut source)
                        _coconut_match_check_10 = True  #679 (line in Coconut source)
            if _coconut_match_check_10:  #679 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #679 (line in Coconut source)
                    x = _coconut_match_set_name_x  #679 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #679 (line in Coconut source)
                    y = _coconut_match_set_name_y  #679 (line in Coconut source)

            if _coconut_match_check_10:  #679 (line in Coconut source)

                    return x + y  #679 (line in Coconut source)

        if not _coconut_match_check_10:  #680 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #680 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #680 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #680 (line in Coconut source)
            if TYPE_CHECKING:  #680 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #680 (line in Coconut source)
                x = _coconut_sentinel  #680 (line in Coconut source)
                y = _coconut_sentinel  #680 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #680 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #680 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #680 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_105, _Iterator):  #680 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_105  #680 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_106  #680 (line in Coconut source)
                    if not _coconut_match_kwargs:  #680 (line in Coconut source)
                        _coconut_match_check_10 = True  #680 (line in Coconut source)
            if _coconut_match_check_10:  #680 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #680 (line in Coconut source)
                    x = _coconut_match_set_name_x  #680 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #680 (line in Coconut source)
                    y = _coconut_match_set_name_y  #680 (line in Coconut source)

            if _coconut_match_check_10:  #680 (line in Coconut source)

                    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #680 (line in Coconut source)

        if not _coconut_match_check_10:  #681 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #681 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #681 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #681 (line in Coconut source)
            if TYPE_CHECKING:  #681 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #681 (line in Coconut source)
                x = _coconut_sentinel  #681 (line in Coconut source)
                y = _coconut_sentinel  #681 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #681 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #681 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #681 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_107, _Iterable):  #681 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_107  #681 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_108  #681 (line in Coconut source)
                    if not _coconut_match_kwargs:  #681 (line in Coconut source)
                        _coconut_match_check_10 = True  #681 (line in Coconut source)
            if _coconut_match_check_10:  #681 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #681 (line in Coconut source)
                    x = _coconut_match_set_name_x  #681 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #681 (line in Coconut source)
                    y = _coconut_match_set_name_y  #681 (line in Coconut source)

            if _coconut_match_check_10:  #681 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #681 (line in Coconut source)

        if not _coconut_match_check_10:  #682 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #682 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #682 (line in Coconut source)
            if TYPE_CHECKING:  #682 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #682 (line in Coconut source)
                x = _coconut_sentinel  #682 (line in Coconut source)
            if (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #682 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #682 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_109  #682 (line in Coconut source)
                if not _coconut_match_kwargs:  #682 (line in Coconut source)
                    _coconut_match_check_10 = True  #682 (line in Coconut source)
            if _coconut_match_check_10:  #682 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #682 (line in Coconut source)
                    x = _coconut_match_set_name_x  #682 (line in Coconut source)

            if _coconut_match_check_10:  #682 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Alternative", x)  #682 (line in Coconut source)



        if _coconut_match_check_10 is False:  #674 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alt:', _coconut_match_args)  #674 (line in Coconut source)




if TYPE_CHECKING:  #685 (line in Coconut source)
    def alt(x: T.Any, y: T.Any) -> T.Any:  #685 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #685 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #685 (line in Coconut source)
else:  #685 (line in Coconut source)
    @_coconut_mark_as_match  #685 (line in Coconut source)
    def alt(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #685 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #685 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #685 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #685 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #685 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #685 (line in Coconut source)
        if TYPE_CHECKING:  #685 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #685 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #685 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #685 (line in Coconut source)
        if not _coconut_match_check_11:  #693 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #693 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #693 (line in Coconut source)
            if TYPE_CHECKING:  #693 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_sentinel  #693 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_sentinel  #693 (line in Coconut source)
                y = _coconut_sentinel  #693 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #693 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[0]  #693 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #693 (line in Coconut source)
                _coconut_match_temp_113 = Empty  #693 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_112  #693 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_110, _coconut_match_temp_113)):  #693 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut.getattr(_coconut_match_temp_113, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_113, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_113)  #693 (line in Coconut source)
                    if not _coconut_match_kwargs:  #693 (line in Coconut source)
                        _coconut_match_check_11 = True  #693 (line in Coconut source)
            if _coconut_match_check_11:  #693 (line in Coconut source)
                _coconut_match_check_11 = False  #693 (line in Coconut source)
                if not _coconut_match_check_11:  #693 (line in Coconut source)
                    if _coconut_match_temp_111:  #693 (line in Coconut source)
                        if TYPE_CHECKING:  #693 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_110, Empty)  #693 (line in Coconut source)
                        _coconut_match_temp_114 = (_coconut_tuple_len(_coconut_match_temp_110) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_110, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_110) <= _coconut.len(_coconut.getattr(_coconut_match_temp_110, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_110, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_110, i) == _coconut.getattr(_coconut_match_temp_110, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_110, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_110, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_110) == 0  #693 (line in Coconut source)
                        if _coconut_match_temp_114:  #693 (line in Coconut source)
                            _coconut_match_check_11 = True  #693 (line in Coconut source)

                if not _coconut_match_check_11 and not TYPE_CHECKING:  #693 (line in Coconut source)
                    if not _coconut_match_temp_111:  #693 (line in Coconut source)
                        _coconut_match_temp_115 = _coconut_self_match(Empty, _coconut_match_temp_110)  #693 (line in Coconut source)
                        _coconut_match_check_11 = True  #693 (line in Coconut source)
                    if _coconut_match_check_11:  #693 (line in Coconut source)
                        _coconut_match_check_11 = False  #693 (line in Coconut source)
                        if not _coconut_match_check_11 and not TYPE_CHECKING:  #693 (line in Coconut source)
                            if _coconut_match_temp_115:  #693 (line in Coconut source)
                                _coconut_match_check_11 = True  #693 (line in Coconut source)

                        if not _coconut_match_check_11:  #693 (line in Coconut source)
                            if not _coconut_match_temp_115:  #693 (line in Coconut source)
                                _coconut_match_check_11 = True  #693 (line in Coconut source)




            if _coconut_match_check_11:  #693 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #693 (line in Coconut source)
                    y = _coconut_match_set_name_y  #693 (line in Coconut source)

            if _coconut_match_check_11:  #693 (line in Coconut source)

                    return y  #693 (line in Coconut source)

        if not _coconut_match_check_11:  #694 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[1], Empty)):  #694 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #694 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #694 (line in Coconut source)
                if TYPE_CHECKING:  #694 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #694 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_sentinel  #694 (line in Coconut source)
                    _coconut_match_temp_117 = _coconut_sentinel  #694 (line in Coconut source)
                    x = _coconut_sentinel  #694 (line in Coconut source)
                if (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #694 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #694 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_args[1]  #694 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_118  #694 (line in Coconut source)
                    _coconut_match_temp_119 = Empty  #694 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_116, _coconut_match_temp_119)):  #694 (line in Coconut source)
                        _coconut_match_temp_117 = _coconut.getattr(_coconut_match_temp_119, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_119, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_119)  #694 (line in Coconut source)
                        if not _coconut_match_kwargs:  #694 (line in Coconut source)
                            _coconut_match_check_11 = True  #694 (line in Coconut source)
                if _coconut_match_check_11:  #694 (line in Coconut source)
                    _coconut_match_check_11 = False  #694 (line in Coconut source)
                    if not _coconut_match_check_11:  #694 (line in Coconut source)
                        if _coconut_match_temp_117:  #694 (line in Coconut source)
                            if TYPE_CHECKING:  #694 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_116, Empty)  #694 (line in Coconut source)
                            _coconut_match_temp_120 = (_coconut_tuple_len(_coconut_match_temp_116) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_116, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_116) <= _coconut.len(_coconut.getattr(_coconut_match_temp_116, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_116, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_116, i) == _coconut.getattr(_coconut_match_temp_116, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_116, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_116, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_116) == 0  #694 (line in Coconut source)
                            if _coconut_match_temp_120:  #694 (line in Coconut source)
                                _coconut_match_check_11 = True  #694 (line in Coconut source)

                    if not _coconut_match_check_11 and not TYPE_CHECKING:  #694 (line in Coconut source)
                        if not _coconut_match_temp_117:  #694 (line in Coconut source)
                            _coconut_match_temp_121 = _coconut_self_match(Empty, _coconut_match_temp_116)  #694 (line in Coconut source)
                            _coconut_match_check_11 = True  #694 (line in Coconut source)
                        if _coconut_match_check_11:  #694 (line in Coconut source)
                            _coconut_match_check_11 = False  #694 (line in Coconut source)
                            if not _coconut_match_check_11 and not TYPE_CHECKING:  #694 (line in Coconut source)
                                if _coconut_match_temp_121:  #694 (line in Coconut source)
                                    _coconut_match_check_11 = True  #694 (line in Coconut source)

                            if not _coconut_match_check_11:  #694 (line in Coconut source)
                                if not _coconut_match_temp_121:  #694 (line in Coconut source)
                                    _coconut_match_check_11 = True  #694 (line in Coconut source)




                if _coconut_match_check_11:  #694 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #694 (line in Coconut source)
                        x = _coconut_match_set_name_x  #694 (line in Coconut source)

            if _coconut_match_check_11:  #694 (line in Coconut source)

                    return x  #694 (line in Coconut source)

        if not _coconut_match_check_11:  #695 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #695 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #695 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #695 (line in Coconut source)
            if TYPE_CHECKING:  #695 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #695 (line in Coconut source)
                x = _coconut_sentinel  #695 (line in Coconut source)
                y = _coconut_sentinel  #695 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #695 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #695 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #695 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_122  #695 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_123  #695 (line in Coconut source)
                if not _coconut_match_kwargs:  #695 (line in Coconut source)
                    _coconut_match_check_11 = True  #695 (line in Coconut source)
            if _coconut_match_check_11:  #695 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #695 (line in Coconut source)
                    x = _coconut_match_set_name_x  #695 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #695 (line in Coconut source)
                    y = _coconut_match_set_name_y  #695 (line in Coconut source)

            if _coconut_match_check_11:  #695 (line in Coconut source)

                    return (lambda rx: _alt(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #695 (line in Coconut source)



        if _coconut_match_check_11 is False:  #685 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def alt:', _coconut_match_args)  #685 (line in Coconut source)




mplus = alt  #698 (line in Coconut source)

#: mzero :: MonadPlus m => m a
mzero: T.Any = empty  #701 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #701 (line in Coconut source)


@_coconut_tco  #704 (line in Coconut source)
def guard(cond: bool) -> T.Any:  #704 (line in Coconut source)
    """
    guard :: Alternative f => Bool -> f ()
    """  #707 (line in Coconut source)
    if cond:  #708 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #708 (line in Coconut source)
    return empty  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guard)  #704 (line in Coconut source)


@_coconut_tco  #711 (line in Coconut source)
def optional(xs: T.Any) -> T.Any:  #711 (line in Coconut source)
    """
    import Control.Applicative
    optional :: Alternative f => f a -> f (Maybe a)
    """  #715 (line in Coconut source)
    from prelude.base.types import Just  #716 (line in Coconut source)
    from prelude.base.types import nothing  #716 (line in Coconut source)
    return _coconut_tail_call_of((alt))(fmap(Just, xs), pure(nothing))  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #711 (line in Coconut source)


__all__ = ["bot", "Monadic", "Polymorphic", "Pure", "Fail", "Mempty", "Empty", "Deferred", "Lift", "LiftIO", "lift", "liftIO", "rebuild", "pure_as", "fail_as", "mempty_as", "empty_as", "mempty", "empty", "pure", "return_", "fail", "asTypeOf", "SupportsFmap", "fmap", "fmapConst", "fmapFlipped", "fmapConstFlipped", "void", "ap", "liftA", "liftA2", "liftA3", "seqAr", "seqAl", "apFlipped", "SupportsBind", "bind", "bindFrom", "seqM", "join", "kleisli", "kleisliFrom", "liftM", "liftM2", "mappend", "mconcat", "sconcat", "stimes", "alt", "mplus", "mzero", "guard", "optional"]  #720 (line in Coconut source)
