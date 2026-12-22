#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x665ff95e

# Compiled with Coconut version 3.4.0-post_dev11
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
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
    @_coconut_match_params('0 example, items', {"example": 'T.Any', "items": '_coconut.typing.Iterable[T.Any]', "return": 'T.Any'})  #100 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #103 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #103 (line in Coconut source)
            if TYPE_CHECKING:  #103 (line in Coconut source)
                example = _coconut_sentinel  #103 (line in Coconut source)
                items = _coconut_sentinel  #103 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #103 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #106 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #106 (line in Coconut source)
                example = _coconut_sentinel  #106 (line in Coconut source)
                items = _coconut_sentinel  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #106 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #113 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #113 (line in Coconut source)
            if TYPE_CHECKING:  #113 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #113 (line in Coconut source)
                example = _coconut_sentinel  #113 (line in Coconut source)
                items = _coconut_sentinel  #113 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #113 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #114 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  # type: ignore  #114 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  # type: ignore  #114 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #114 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #114 (line in Coconut source)
                example = _coconut_sentinel  # type: ignore  #114 (line in Coconut source)
                items = _coconut_sentinel  # type: ignore  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  # type: ignore  #114 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #115 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                example = _coconut_sentinel  #115 (line in Coconut source)
                items = _coconut_sentinel  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #115 (line in Coconut source)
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
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #116 (line in Coconut source)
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
    @_coconut_match_params('0 x, example', {"x": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #142 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #144 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                x = _coconut_sentinel  #144 (line in Coconut source)
                example = _coconut_sentinel  #144 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #144 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #145 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #145 (line in Coconut source)
                x = _coconut_sentinel  #145 (line in Coconut source)
                example = _coconut_sentinel  #145 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #145 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #146 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #146 (line in Coconut source)
                x = _coconut_sentinel  #146 (line in Coconut source)
                example = _coconut_sentinel  #146 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #146 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #147 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #147 (line in Coconut source)
                x = _coconut_sentinel  #147 (line in Coconut source)
                example = _coconut_sentinel  #147 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #147 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #148 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #148 (line in Coconut source)
                x = _coconut_sentinel  #148 (line in Coconut source)
                example = _coconut_sentinel  #148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #148 (line in Coconut source)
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
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #149 (line in Coconut source)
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
    @_coconut_match_params('0 msg, example', {"msg": 'str', "example": 'T.Any', "return": 'T.Any'})  #153 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #155 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                msg = _coconut_sentinel  #155 (line in Coconut source)
                example = _coconut_sentinel  #155 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #155 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #156 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #156 (line in Coconut source)
                msg = _coconut_sentinel  #156 (line in Coconut source)
                example = _coconut_sentinel  #156 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #156 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #157 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #157 (line in Coconut source)
                msg = _coconut_sentinel  #157 (line in Coconut source)
                example = _coconut_sentinel  #157 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #157 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #158 (line in Coconut source)
                example = _coconut_sentinel  #158 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #158 (line in Coconut source)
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
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("msg" not in _coconut_match_kwargs):  #159 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[0]  #159 (line in Coconut source)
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
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #164 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                example = _coconut_sentinel  #166 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #166 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_30  #166 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #167 (line in Coconut source)
                example = _coconut_sentinel  #167 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #167 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_31  #167 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #168 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #168 (line in Coconut source)
                example = _coconut_sentinel  #168 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #168 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_32  #168 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #169 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #169 (line in Coconut source)
            if TYPE_CHECKING:  #169 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #169 (line in Coconut source)
                example = _coconut_sentinel  #169 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #169 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_33):  #169 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_33  #169 (line in Coconut source)
                    if not _coconut_match_kwargs:  #169 (line in Coconut source)
                        _coconut_match_check_3 = True  #169 (line in Coconut source)
            if _coconut_match_check_3:  #169 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #169 (line in Coconut source)
                    example = _coconut_match_set_name_example  #169 (line in Coconut source)

            if _coconut_match_check_3:  #169 (line in Coconut source)

                    return const(mempty)  #169 (line in Coconut source)

        if not _coconut_match_check_3:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #170 (line in Coconut source)
                example = _coconut_sentinel  #170 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #170 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_34  #170 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #174 (line in Coconut source)
            if TYPE_CHECKING:  #174 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #174 (line in Coconut source)
                example = _coconut_sentinel  #174 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #174 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_35):  #174 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_35  #174 (line in Coconut source)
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
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #175 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_36  #175 (line in Coconut source)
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
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #179 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #181 (line in Coconut source)
            if TYPE_CHECKING:  #181 (line in Coconut source)
                example = _coconut_sentinel  #181 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #181 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_37  #181 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #182 (line in Coconut source)
            if TYPE_CHECKING:  #182 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #182 (line in Coconut source)
                example = _coconut_sentinel  #182 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #182 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_38):  #182 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_38  #182 (line in Coconut source)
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
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #183 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_39  #183 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #186 (line in Coconut source)
    def __hash__(self):  #186 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #186 (line in Coconut source)
    if not TYPE_CHECKING:  #186 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #186 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #186 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #186 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #186 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (val,) = _coconut.data_field_getters(1)  #186 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #186 (line in Coconut source)

    @_coconut_tco  #192 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #192 (line in Coconut source)
        return _coconut_tail_call_of(pure_as)(self.val, example)  #193 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #195 (line in Coconut source)
        return Pure(func(self.val))  #196 (line in Coconut source)


    @_coconut_tco  #198 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #198 (line in Coconut source)
        return _coconut_tail_call_of(func)(self.val)  #199 (line in Coconut source)


    def __call__(self, *args: T.Any, **kwargs: T.Any) -> T.Any:  #201 (line in Coconut source)
        """pure in the function (reader) Applicative ignores its argument"""  #202 (line in Coconut source)
        return self.val  #203 (line in Coconut source)


    def __repr__(self) -> str:  #205 (line in Coconut source)
        return "pure(" + repr(self.val) + ")"  #206 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #206 (line in Coconut source)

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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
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



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #227 (line in Coconut source)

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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #230 (line in Coconut source)
    def __hash__(self):  #230 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #230 (line in Coconut source)
    if not TYPE_CHECKING:  #230 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #230 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #230 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #230 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #230 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, op,) = _coconut.data_field_getters(2)  #230 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #230 (line in Coconut source)

    @_coconut_tco  #237 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #237 (line in Coconut source)
        return _coconut_tail_call_of(self.op)((asTypeOf)(self.inner, example))  #238 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #240 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #241 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #243 (line in Coconut source)
        return Deferred(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #244 (line in Coconut source)


    def __repr__(self) -> str:  #246 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #246 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #246 (line in Coconut source)

class ByType(_coconut.collections.namedtuple("ByType", ('name', 'at')), Polymorphic):  #249 (line in Coconut source)
    """
    A class method's result before its type is known, for methods that the
    prelude looks up with a function: at(example) gives it at a type.
    """  #253 (line in Coconut source)

    __slots__ = ()  #249 (line in Coconut source)
    _coconut_is_data = True  #249 (line in Coconut source)
    __match_args__ = ('name', 'at')  #249 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #249 (line in Coconut source)
    def __eq__(self, other):  #249 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #249 (line in Coconut source)
    def __hash__(self):  #249 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #249 (line in Coconut source)
    if not TYPE_CHECKING:  #249 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #249 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #249 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #249 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #249 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, at,) = _coconut.data_field_getters(2)  #249 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #249 (line in Coconut source)

    @_coconut_tco  #255 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #255 (line in Coconut source)
        return _coconut_tail_call_of(self.at)(example)  #256 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #258 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #259 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #261 (line in Coconut source)
        return Deferred(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #262 (line in Coconut source)


    def __repr__(self) -> str:  #264 (line in Coconut source)
        return "<{_coconut_format_0}>".format(_coconut_format_0=(self.name))  #264 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #264 (line in Coconut source)

class Lift(_coconut.collections.namedtuple("Lift", ('m',)), Polymorphic):  #267 (line in Coconut source)
    """
    lift(m) before it knows what monad transformer it's lifting into;
    resolved using the __lift__ method (see asTypeOf)
    """  #271 (line in Coconut source)

    __slots__ = ()  #267 (line in Coconut source)
    _coconut_is_data = True  #267 (line in Coconut source)
    __match_args__ = ('m',)  #267 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #267 (line in Coconut source)
    def __eq__(self, other):  #267 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #267 (line in Coconut source)
    def __hash__(self):  #267 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #267 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #267 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #267 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #267 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #267 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #267 (line in Coconut source)

    @_coconut_tco  #273 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #273 (line in Coconut source)
        if (defines)(example, "__lift__"):  #274 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__lift__"))(self.m)  #274 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadTrans", example)  #274 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #276 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #277 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #279 (line in Coconut source)
        return Deferred(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #280 (line in Coconut source)


    def __repr__(self) -> str:  #282 (line in Coconut source)
        return "lift(" + repr(self.m) + ")"  #282 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #282 (line in Coconut source)

class LiftIO(_coconut.collections.namedtuple("LiftIO", ('io',)), Polymorphic):  #285 (line in Coconut source)
    """
    liftIO(io) before it knows what monad it's lifting into;
    resolved using the __liftIO__ method (see asTypeOf)
    """  #289 (line in Coconut source)

    __slots__ = ()  #285 (line in Coconut source)
    _coconut_is_data = True  #285 (line in Coconut source)
    __match_args__ = ('io',)  #285 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #285 (line in Coconut source)
    def __eq__(self, other):  #285 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #285 (line in Coconut source)
    def __hash__(self):  #285 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #285 (line in Coconut source)
    if not TYPE_CHECKING:  #285 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #285 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #285 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #285 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #285 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (io,) = _coconut.data_field_getters(1)  #285 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #285 (line in Coconut source)

    @_coconut_tco  #291 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #291 (line in Coconut source)
        if (defines)(example, "__liftIO__"):  #292 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__liftIO__"))(self.io)  #292 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadIO", example)  #292 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #294 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #295 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #297 (line in Coconut source)
        return Deferred(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #298 (line in Coconut source)


    def __repr__(self) -> str:  #300 (line in Coconut source)
        return "liftIO(" + repr(self.io) + ")"  #300 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #300 (line in Coconut source)

def lift(m: T.Any) -> T.Any:  #303 (line in Coconut source)
    """
    lift :: (MonadTrans t, Monad m) => m a -> t m a
    -- lift is overridden by the static __lift__ method of monad transformers
    """  #307 (line in Coconut source)
    return Lift(m)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift)  #303 (line in Coconut source)


def liftIO(io: T.Any) -> T.Any:  #311 (line in Coconut source)
    """
    liftIO :: MonadIO m => IO a -> m a
    -- liftIO is overridden by the static __liftIO__ method (which IO and
    --  the monad transformers define)
    """  #316 (line in Coconut source)
    return LiftIO(io)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIO)  #311 (line in Coconut source)


class Mempty(_coconut.collections.namedtuple("Mempty", ()), Polymorphic):  #320 (line in Coconut source)
    """
    mempty before it knows what Monoid it's in;
    resolved using the __mempty__ method (see asTypeOf)
    """  #324 (line in Coconut source)

    __slots__ = ()  #320 (line in Coconut source)
    _coconut_is_data = True  #320 (line in Coconut source)
    __match_args__ = ()  #320 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #320 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #320 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #320 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #320 (line in Coconut source)
    def __eq__(self, other):  #320 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #320 (line in Coconut source)
    def __hash__(self):  #320 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #320 (line in Coconut source)
    if not TYPE_CHECKING:  #320 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #320 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #320 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #320 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #320 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #320 (line in Coconut source)

    @_coconut_tco  #326 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #326 (line in Coconut source)
        return _coconut_tail_call_of(mempty_as)(example)  #327 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> T.Any:  #329 (line in Coconut source)
        return other  #329 (line in Coconut source)


    def __repr__(self) -> str:  #331 (line in Coconut source)
        return "mempty"  #331 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #331 (line in Coconut source)

class Empty(_coconut.collections.namedtuple("Empty", ()), Polymorphic):  #334 (line in Coconut source)
    """
    empty before it knows what Alternative it's in;
    resolved using the __empty__ method (see asTypeOf)
    """  #338 (line in Coconut source)

    __slots__ = ()  #334 (line in Coconut source)
    _coconut_is_data = True  #334 (line in Coconut source)
    __match_args__ = ()  #334 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #334 (line in Coconut source)
    def __eq__(self, other):  #334 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #334 (line in Coconut source)
    def __hash__(self):  #334 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #334 (line in Coconut source)
    if not TYPE_CHECKING:  #334 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #334 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #334 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #334 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #334 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #334 (line in Coconut source)

    @_coconut_tco  #340 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #340 (line in Coconut source)
        return _coconut_tail_call_of(empty_as)(example)  #341 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #343 (line in Coconut source)
        return self  #343 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #345 (line in Coconut source)
        return self  #345 (line in Coconut source)


    def __alt__(self, other: T.Any) -> T.Any:  #347 (line in Coconut source)
        return other  #347 (line in Coconut source)


    def __repr__(self) -> str:  #349 (line in Coconut source)
        return "empty"  #349 (line in Coconut source)


#: mempty :: Monoid a => a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #349 (line in Coconut source)

mempty: T.Any = Mempty()  #353 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #353 (line in Coconut source)

#: empty :: Alternative f => f a
empty: T.Any = Empty()  #356 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #356 (line in Coconut source)


def pure(x: T.Any) -> T.Any:  #359 (line in Coconut source)
    """
    pure :: Applicative f => a -> f a
    -- pure is overridden by the __pure__ method;
    --  until it meets a value of a concrete Applicative,
    --  pure(x) is a placeholder that acts like any Applicative
    """  #365 (line in Coconut source)
    return Pure(x)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure)  #359 (line in Coconut source)


return_ = pure  #369 (line in Coconut source)


def fail(msg: str) -> T.Any:  #372 (line in Coconut source)
    """
    fail :: MonadFail m => String -> m a
    -- fail is overridden by the __fail__ method
    """  #376 (line in Coconut source)
    return Fail(msg)  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail)  #372 (line in Coconut source)


_RESOLUTION_LIMIT = 8  #380 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def _resolve(x: T.Any, y: T.Any, depth: int=0) -> T.Any:  #383 (line in Coconut source)
    while True:  #383 (line in Coconut source)
        if depth < _RESOLUTION_LIMIT and (isinstance)(x, Polymorphic) and not (isinstance)(y, Polymorphic):  #384 (line in Coconut source)
            try:  #385 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #385 (line in Coconut source)
            except _coconut.NameError:  #385 (line in Coconut source)
                _coconut_tre_check_0 = False  #385 (line in Coconut source)
            if _coconut_tre_check_0:  #385 (line in Coconut source)
                (x, y, depth,) = (x.resolve_as(y), y, depth + 1,)  #385 (line in Coconut source)
                continue  #385 (line in Coconut source)
            else:  #385 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.resolve_as(y), y, depth + 1)  #385 (line in Coconut source)

        return x  #386 (line in Coconut source)
        return None  #383 (line in Coconut source)


_coconut_recursive_func_0 = _resolve  #383 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve)  #383 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #389 (line in Coconut source)

@_coconut_tco  #389 (line in Coconut source)
def asTypeOf(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #389 (line in Coconut source)
    """
    asTypeOf :: a -> a -> a
    -- asTypeOf(x, y) is x, but with the placeholders pure(...), fail(...),
    --  mempty, and empty resolved to the type of y
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of(_resolve)(x, y)  #395 (line in Coconut source)


# Functor:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTypeOf)  #389 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #401 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #401 (line in Coconut source)
class SupportsFmap(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #401 (line in Coconut source)
    """Anything with an __fmap__ method."""  #402 (line in Coconut source)
    def __fmap__(self, func: _coconut_typevar_F_0, /) -> _coconut_typevar_R_0:  #403 (line in Coconut source)
        return bot  #403 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #403 (line in Coconut source)

if TYPE_CHECKING:  #406 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #406 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #406 (line in Coconut source)
    _coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #406 (line in Coconut source)
    _coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #406 (line in Coconut source)
    @_coconut.typing.overload  #406 (line in Coconut source)
    @_coconut_tco  #406 (line in Coconut source)
    def fmap(func: _coconut_typevar_F_1, obj: SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #406 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #406 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #406 (line in Coconut source)
    @_coconut.typing.overload  #406 (line in Coconut source)
    @_coconut_tco  #406 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0], obj: _coconut.typing.Sequence[_coconut_typevar_A_2]) -> _coconut.typing.Sequence[_coconut_typevar_B_0]:  #406 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #406 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #406 (line in Coconut source)
    @_coconut.typing.overload  #406 (line in Coconut source)
    @_coconut_tco  #406 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[str], str], obj: str) -> str:  #406 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #406 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #406 (line in Coconut source)
    @_coconut.typing.overload  #406 (line in Coconut source)
    @_coconut_tco  #406 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0], obj: T.Tuple[_coconut_typevar_A_2, ...]) -> T.Tuple[_coconut_typevar_B_0, ...]:  #406 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #406 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #406 (line in Coconut source)
    @_coconut.typing.overload  #406 (line in Coconut source)
    @_coconut_tco  #406 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0], obj: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #406 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #406 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #406 (line in Coconut source)
    @_coconut.typing.overload  #406 (line in Coconut source)
    @_coconut_tco  #406 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0], obj: _coconut.typing.Callable[..., _coconut_typevar_A_2]) -> _coconut.typing.Callable[..., _coconut_typevar_B_0]:  #406 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #406 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #406 (line in Coconut source)
    @_coconut.typing.overload  #406 (line in Coconut source)
    @_coconut_tco  #406 (line in Coconut source)
    def fmap(func: T.Any, obj: T.Any) -> T.Any:  #406 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #406 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #406 (line in Coconut source)
    @_coconut_tco  #406 (line in Coconut source)
    def fmap(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #406 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #406 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #406 (line in Coconut source)
else:  #406 (line in Coconut source)
    @_coconut_tco  #406 (line in Coconut source)
    @_coconut_match_params('0 func, obj')  #411 (line in Coconut source)
    def fmap(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #406 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #406 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #406 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #406 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #406 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #406 (line in Coconut source)
        if TYPE_CHECKING:  #406 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #406 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #406 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #406 (line in Coconut source)
        if not _coconut_match_check_5:  #419 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #419 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #419 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #419 (line in Coconut source)
            if TYPE_CHECKING:  #419 (line in Coconut source)
                func = _coconut_sentinel  #419 (line in Coconut source)
                obj = _coconut_sentinel  #419 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #419 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #419 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #419 (line in Coconut source)
                if (declares)(_coconut_match_temp_41, "__fmap__"):  #419 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_40  #419 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_41  #419 (line in Coconut source)
                    if not _coconut_match_kwargs:  #419 (line in Coconut source)
                        _coconut_match_check_5 = True  #419 (line in Coconut source)
            if _coconut_match_check_5:  #419 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #419 (line in Coconut source)
                    func = _coconut_match_set_name_func  #419 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #419 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #419 (line in Coconut source)

            if _coconut_match_check_5:  #419 (line in Coconut source)

                    return _coconut_tail_call_of(method(obj, "__fmap__"))(func)  #419 (line in Coconut source)

        if not _coconut_match_check_5:  #420 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #420 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #420 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #420 (line in Coconut source)
            if TYPE_CHECKING:  #420 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #420 (line in Coconut source)
                func = _coconut_sentinel  #420 (line in Coconut source)
                obj = _coconut_sentinel  #420 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #420 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #420 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #420 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_43):  #420 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_42  #420 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_43  #420 (line in Coconut source)
                    if not _coconut_match_kwargs:  #420 (line in Coconut source)
                        _coconut_match_check_5 = True  #420 (line in Coconut source)
            if _coconut_match_check_5:  #420 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #420 (line in Coconut source)
                    func = _coconut_match_set_name_func  #420 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #420 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #420 (line in Coconut source)
            if _coconut_match_check_5 and not (not (defines)(obj, "__fmap__")):  #420 (line in Coconut source)
                _coconut_match_check_5 = False  #420 (line in Coconut source)
# (a String is a list of Chars, so this gives back a str only for Char results,
            if _coconut_match_check_5:  #420 (line in Coconut source)

                    if TYPE_CHECKING:  #420 (line in Coconut source)
                        assert not (defines)(obj, "__fmap__")  #420 (line in Coconut source)
                    return _coconut_forward_compose(obj, func)  #420 (line in Coconut source)

#  where Coconut's fmap would join longer strs or raise on anything else)

        if not _coconut_match_check_5:  #423 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #423 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #423 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #423 (line in Coconut source)
            if TYPE_CHECKING:  #423 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #423 (line in Coconut source)
                func = _coconut_sentinel  #423 (line in Coconut source)
                obj = _coconut_sentinel  #423 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #423 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #423 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #423 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_45, (str, bytes, bytearray)):  #423 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_44  #423 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_45  #423 (line in Coconut source)
                    if not _coconut_match_kwargs:  #423 (line in Coconut source)
                        _coconut_match_check_5 = True  #423 (line in Coconut source)
            if _coconut_match_check_5:  #423 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #423 (line in Coconut source)
                    func = _coconut_match_set_name_func  #423 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #423 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #423 (line in Coconut source)
# (Coconut's fmap maps a Mapping's items and rebuilds it; Haskell's maps its values)
            if _coconut_match_check_5:  #423 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(obj, map(func, obj))  #423 (line in Coconut source)


        if not _coconut_match_check_5:  #425 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #425 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #425 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #425 (line in Coconut source)
            if TYPE_CHECKING:  #425 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #425 (line in Coconut source)
                func = _coconut_sentinel  #425 (line in Coconut source)
                obj = _coconut_sentinel  #425 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #425 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #425 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #425 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_47, _Mapping):  #425 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_46  #425 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_47  #425 (line in Coconut source)
                    if not _coconut_match_kwargs:  #425 (line in Coconut source)
                        _coconut_match_check_5 = True  #425 (line in Coconut source)
            if _coconut_match_check_5:  #425 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #425 (line in Coconut source)
                    func = _coconut_match_set_name_func  #425 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #425 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #425 (line in Coconut source)
            if _coconut_match_check_5 and not (not (defines)(obj, "__fmap__")):  #425 (line in Coconut source)
                _coconut_match_check_5 = False  #425 (line in Coconut source)

            if _coconut_match_check_5:  #425 (line in Coconut source)

                    if TYPE_CHECKING:  #425 (line in Coconut source)
                        assert not (defines)(obj, "__fmap__")  #425 (line in Coconut source)
                    if TYPE_CHECKING:  #426 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #426 (line in Coconut source)
                    else:  #426 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #426 (line in Coconut source)
                        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #426 (line in Coconut source)
                            _coconut_match_check_6 = False  #426 (line in Coconut source)
                            _coconut_match_temp_48 = False  #426 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_sentinel  #426 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_sentinel  #426 (line in Coconut source)
                            if TYPE_CHECKING:  #426 (line in Coconut source)
                                k = _coconut_sentinel  #426 (line in Coconut source)
                                v = _coconut_sentinel  #426 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #426 (line in Coconut source)
                            if _coconut_match_first_arg is not _coconut_sentinel:  #426 (line in Coconut source)
                                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #426 (line in Coconut source)
                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #426 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #426 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut_match_args[0]  #426 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_49, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_49) == 2):  #426 (line in Coconut source)
                                    _coconut_match_temp_48 = _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)  #426 (line in Coconut source)
                                    _coconut_match_set_name_k = _coconut_match_temp_49[0]  #426 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_49[1]  #426 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #426 (line in Coconut source)
                                        _coconut_match_check_6 = True  #426 (line in Coconut source)
                            if _coconut_match_check_6:  #426 (line in Coconut source)
                                if _coconut_match_set_name_k is not _coconut_sentinel:  #426 (line in Coconut source)
                                    k = _coconut_match_set_name_k  #426 (line in Coconut source)
                                if _coconut_match_set_name_v is not _coconut_sentinel:  #426 (line in Coconut source)
                                    v = _coconut_match_set_name_v  #426 (line in Coconut source)
                            if _coconut_match_check_6 and (_coconut_match_temp_48):  #426 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, obj `isinstance` _Mapping if not obj `defines` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #426 (line in Coconut source)
                            if _coconut_match_check_6 is False:  #426 (line in Coconut source)
                                raise _coconut_FunctionMatchError('case(func, obj `isinstance` _Mapping if not obj `defines` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)', _coconut_match_args)  #426 (line in Coconut source)
                            return (k, func(v))  #426 (line in Coconut source)

                    return _coconut_tail_call_of(_builtin_fmap)((((lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), obj)  #425 (line in Coconut source)

        if not _coconut_match_check_5:  #426 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #426 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #426 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #426 (line in Coconut source)
            if TYPE_CHECKING:  #426 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #426 (line in Coconut source)
                func = _coconut_sentinel  #426 (line in Coconut source)
                obj = _coconut_sentinel  #426 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #426 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #426 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #426 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_50  #426 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_51  #426 (line in Coconut source)
                if not _coconut_match_kwargs:  #426 (line in Coconut source)
                    _coconut_match_check_5 = True  #426 (line in Coconut source)
            if _coconut_match_check_5:  #426 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #426 (line in Coconut source)
                    func = _coconut_match_set_name_func  #426 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #426 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #426 (line in Coconut source)

            if _coconut_match_check_5:  #426 (line in Coconut source)

                    return _coconut_tail_call_of(_builtin_fmap)(func, obj)  #426 (line in Coconut source)



        if _coconut_match_check_5 is False:  #406 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\fmap[A, B, R, F]:', _coconut_match_args)  #406 (line in Coconut source)




@_coconut_tco  #429 (line in Coconut source)
def fmapConst(x: T.Any, obj: T.Any) -> T.Any:  #429 (line in Coconut source)
    """
    fmapConst :: Functor f => a -> f b -> f a
    fmapConst = (<$)
    """  #433 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(x), obj)  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConst)  #429 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def fmapFlipped(obj: T.Any, func: T.Any) -> T.Any:  #437 (line in Coconut source)
    """
    import Data.Functor
    fmapFlipped :: Functor f => f a -> (a -> b) -> f b
    fmapFlipped = (<&>)
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, obj)  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapFlipped)  #437 (line in Coconut source)


@_coconut_tco  #446 (line in Coconut source)
def fmapConstFlipped(obj: T.Any, x: T.Any) -> T.Any:  #446 (line in Coconut source)
    """
    import Data.Functor
    fmapConstFlipped :: Functor f => f a -> b -> f b
    fmapConstFlipped = ($>)
    """  #451 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)(x, obj)  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConstFlipped)  #446 (line in Coconut source)


@_coconut_tco  #455 (line in Coconut source)
def void(obj: T.Any) -> T.Any:  #455 (line in Coconut source)
    """
    import Data.Functor
    void :: Functor f => f a -> f ()
    """  #459 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)((), obj)  #460 (line in Coconut source)


# Applicative:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(void)  #455 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def ap(fs: T.Any, xs: T.Any) -> T.Any:  #466 (line in Coconut source)
    """
    ap :: Applicative f => f (a -> b) -> f a -> f b
    ap = (<*>)
    -- ap is overridden by the __ap__ method;
    --  the default implementation uses bind and fmap
    """  #472 (line in Coconut source)
    resolved_fs = (asTypeOf)(fs, xs)  #473 (line in Coconut source)
    resolved_xs = (asTypeOf)(xs, resolved_fs)  #474 (line in Coconut source)
    if (defines)(resolved_fs, "__ap__"):  #475 (line in Coconut source)
        return _coconut_tail_call_of(method(resolved_fs, "__ap__"))(resolved_xs)  #476 (line in Coconut source)
    return _coconut_tail_call_of((bind))(resolved_fs, (lambda f: fmap(f, resolved_xs)))  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap)  #466 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #480 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #480 (line in Coconut source)

@_coconut_tco  #480 (line in Coconut source)
def liftA(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_1], xs: T.Any) -> T.Any:  #480 (line in Coconut source)
    """
    liftA :: Applicative f => (a -> b) -> f a -> f b
    """  #483 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, xs)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA)  #480 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #487 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #487 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #487 (line in Coconut source)

@_coconut_tco  #487 (line in Coconut source)
def liftA2(func: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_B_2], _coconut_typevar_C_0], xs: T.Any, ys: T.Any) -> T.Any:  #487 (line in Coconut source)
    """
    liftA2 :: Applicative f => (a -> b -> c) -> f a -> f b -> f c
    -- func should be a two-argument (uncurried) function
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of((ap))(fmap(_coconut_partial(_coconut_partial, func), xs), ys)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2)  #487 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #495 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #495 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #495 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #495 (line in Coconut source)

@_coconut_tco  #495 (line in Coconut source)
def liftA3(func: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_B_3, _coconut_typevar_C_1], _coconut_typevar_D_0], xs: T.Any, ys: T.Any, zs: T.Any) -> T.Any:  #495 (line in Coconut source)
    """
    liftA3 :: Applicative f => (a -> b -> c -> d) -> f a -> f b -> f c -> f d
    """  #498 (line in Coconut source)
    return _coconut_tail_call_of((ap))((ap)(fmap(lambda x: lambda y: lambda z: func(x, y, z), xs), ys), zs)  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA3)  #495 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def seqAr(xs: T.Any, ys: T.Any) -> T.Any:  #502 (line in Coconut source)
    """
    seqAr :: Applicative f => f a -> f b -> f b
    seqAr = (*>)
    """  #506 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda _, y: y, xs, ys)  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAr)  #502 (line in Coconut source)


@_coconut_tco  #510 (line in Coconut source)
def seqAl(xs: T.Any, ys: T.Any) -> T.Any:  #510 (line in Coconut source)
    """
    seqAl :: Applicative f => f a -> f b -> f a
    seqAl = (<*)
    """  #514 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda x, _: x, xs, ys)  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAl)  #510 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def _apply_to(x: T.Any, f: T.Any) -> T.Any:  #518 (line in Coconut source)
    return _coconut_tail_call_of(f)(x)  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_to)  #518 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def apFlipped(xs: T.Any, fs: T.Any) -> T.Any:  #521 (line in Coconut source)
    """
    apFlipped :: Applicative f => f a -> f (a -> b) -> f b
    apFlipped = (<**>)
    """  #525 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(_apply_to, xs, fs)  #526 (line in Coconut source)


# Monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apFlipped)  #521 (line in Coconut source)


_coconut_typevar_F_2 = _coconut.typing.TypeVar("_coconut_typevar_F_2", infer_variance=True)  #532 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #532 (line in Coconut source)
class SupportsBind(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_2, _coconut_typevar_R_2]):  #532 (line in Coconut source)
    """Anything with a __bind__ method."""  #533 (line in Coconut source)
    def __bind__(self, func: _coconut_typevar_F_2, /) -> _coconut_typevar_R_2:  #534 (line in Coconut source)
        return bot  #534 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #534 (line in Coconut source)

def _flat_items(m: T.Any, func: T.Any) -> T.Iterator[T.Any]:  #537 (line in Coconut source)
    return (y for x in m for y in (_foldable_items)(((asTypeOf)(func(x), m))))  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat_items)  #537 (line in Coconut source)


@_coconut_tco  #541 (line in Coconut source)
def _foldable_items(xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #541 (line in Coconut source)
    if (defines)(xs, "__toList__"):  #542 (line in Coconut source)
        return _coconut_tail_call_of(method(xs, "__toList__"))()  #542 (line in Coconut source)
    return xs  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldable_items)  #541 (line in Coconut source)


def _is_polymorphic_monad(m: T.Any) -> bool:  #545 (line in Coconut source)
    return (isinstance)(m, Polymorphic) and (defines)(m, "__bind__")  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_polymorphic_monad)  #545 (line in Coconut source)


if TYPE_CHECKING:  #549 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #549 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #549 (line in Coconut source)
    _coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #549 (line in Coconut source)
    _coconut_typevar_F_3 = _coconut.typing.TypeVar("_coconut_typevar_F_3", infer_variance=True)  #549 (line in Coconut source)
    @_coconut.typing.overload  #549 (line in Coconut source)
    @_coconut_tco  #549 (line in Coconut source)
    def bind(m: SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], func: _coconut_typevar_F_3) -> _coconut_typevar_R_3:  #549 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #549 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #549 (line in Coconut source)
    @_coconut.typing.overload  #549 (line in Coconut source)
    @_coconut_tco  #549 (line in Coconut source)
    def bind(m: _coconut.typing.Sequence[_coconut_typevar_A_6], func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut.typing.Sequence[_coconut_typevar_B_4]]) -> _coconut.typing.Sequence[_coconut_typevar_B_4]:  #549 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #549 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #549 (line in Coconut source)
    @_coconut.typing.overload  #549 (line in Coconut source)
    @_coconut_tco  #549 (line in Coconut source)
    def bind(m: T.Tuple[_coconut_typevar_A_6, ...], func: _coconut.typing.Callable[[_coconut_typevar_A_6], T.Tuple[_coconut_typevar_B_4, ...]]) -> T.Tuple[_coconut_typevar_B_4, ...]:  #549 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #549 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #549 (line in Coconut source)
    @_coconut.typing.overload  #549 (line in Coconut source)
    @_coconut_tco  #549 (line in Coconut source)
    def bind(m: T.Any, func: T.Any) -> T.Any:  #549 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #549 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #549 (line in Coconut source)
    @_coconut_tco  #549 (line in Coconut source)
    def bind(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #549 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #549 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #549 (line in Coconut source)
else:  #549 (line in Coconut source)
    @_coconut_tco  #549 (line in Coconut source)
    @_coconut_match_params('0 m, func')  #556 (line in Coconut source)
    def bind(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #549 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #549 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #549 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #549 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #549 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #549 (line in Coconut source)
        if TYPE_CHECKING:  #549 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #549 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #549 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #549 (line in Coconut source)
        if not _coconut_match_check_7:  #561 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #561 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #561 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #561 (line in Coconut source)
            if TYPE_CHECKING:  #561 (line in Coconut source)
                m = _coconut_sentinel  #561 (line in Coconut source)
                func = _coconut_sentinel  #561 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #561 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #561 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #561 (line in Coconut source)
                if (_is_polymorphic_monad)(_coconut_match_temp_52):  #561 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_52  #561 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_53  #561 (line in Coconut source)
                    if not _coconut_match_kwargs:  #561 (line in Coconut source)
                        _coconut_match_check_7 = True  #561 (line in Coconut source)
            if _coconut_match_check_7:  #561 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #561 (line in Coconut source)
                    m = _coconut_match_set_name_m  #561 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #561 (line in Coconut source)
                    func = _coconut_match_set_name_func  #561 (line in Coconut source)
# (the other cases resolve func's placeholders, like pure(x), against m)
            if _coconut_match_check_7:  #561 (line in Coconut source)

                    return _coconut_tail_call_of(method(m, "__bind__"))(func)  #561 (line in Coconut source)


        if not _coconut_match_check_7:  #563 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #563 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #563 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #563 (line in Coconut source)
            if TYPE_CHECKING:  #563 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #563 (line in Coconut source)
                m = _coconut_sentinel  #563 (line in Coconut source)
                func = _coconut_sentinel  #563 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #563 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #563 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #563 (line in Coconut source)
                if (defines)(_coconut_match_temp_54, "__bind__"):  #563 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_54  #563 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_55  #563 (line in Coconut source)
                    if not _coconut_match_kwargs:  #563 (line in Coconut source)
                        _coconut_match_check_7 = True  #563 (line in Coconut source)
            if _coconut_match_check_7:  #563 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #563 (line in Coconut source)
                    m = _coconut_match_set_name_m  #563 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #563 (line in Coconut source)
                    func = _coconut_match_set_name_func  #563 (line in Coconut source)

            if _coconut_match_check_7:  #563 (line in Coconut source)

                    return _coconut_tail_call_of(method(m, "__bind__"))(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)))  #563 (line in Coconut source)

        if not _coconut_match_check_7:  #564 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #564 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #564 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #564 (line in Coconut source)
            if TYPE_CHECKING:  #564 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #564 (line in Coconut source)
                m = _coconut_sentinel  #564 (line in Coconut source)
                func = _coconut_sentinel  #564 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #564 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #564 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #564 (line in Coconut source)
                if (defines)(_coconut_match_temp_56, "__join__"):  #564 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_56  #564 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_57  #564 (line in Coconut source)
                    if not _coconut_match_kwargs:  #564 (line in Coconut source)
                        _coconut_match_check_7 = True  #564 (line in Coconut source)
            if _coconut_match_check_7:  #564 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #564 (line in Coconut source)
                    m = _coconut_match_set_name_m  #564 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #564 (line in Coconut source)
                    func = _coconut_match_set_name_func  #564 (line in Coconut source)

            if _coconut_match_check_7:  #564 (line in Coconut source)

                    return _coconut_tail_call_of(method(fmap(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)), m), "__join__"))()  #564 (line in Coconut source)

        if not _coconut_match_check_7:  #565 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #565 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #565 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #565 (line in Coconut source)
            if TYPE_CHECKING:  #565 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #565 (line in Coconut source)
                m = _coconut_sentinel  #565 (line in Coconut source)
                func = _coconut_sentinel  #565 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #565 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #565 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #565 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_58):  #565 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_58  #565 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_59  #565 (line in Coconut source)
                    if not _coconut_match_kwargs:  #565 (line in Coconut source)
                        _coconut_match_check_7 = True  #565 (line in Coconut source)
            if _coconut_match_check_7:  #565 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #565 (line in Coconut source)
                    m = _coconut_match_set_name_m  #565 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #565 (line in Coconut source)
                    func = _coconut_match_set_name_func  #565 (line in Coconut source)

            if _coconut_match_check_7:  #565 (line in Coconut source)

                    return _coconut_tail_call_of(m.and_then)(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)))  #565 (line in Coconut source)

        if not _coconut_match_check_7:  #566 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #566 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #566 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #566 (line in Coconut source)
            if TYPE_CHECKING:  #566 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #566 (line in Coconut source)
                m = _coconut_sentinel  #566 (line in Coconut source)
                func = _coconut_sentinel  #566 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #566 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #566 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #566 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_60):  #566 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_60  #566 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_61  #566 (line in Coconut source)
                    if not _coconut_match_kwargs:  #566 (line in Coconut source)
                        _coconut_match_check_7 = True  #566 (line in Coconut source)
            if _coconut_match_check_7:  #566 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #566 (line in Coconut source)
                    m = _coconut_match_set_name_m  #566 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #566 (line in Coconut source)
                    func = _coconut_match_set_name_func  #566 (line in Coconut source)

            if _coconut_match_check_7:  #566 (line in Coconut source)

                    return lambda r: func(m(r))(r)  #566 (line in Coconut source)

        if not _coconut_match_check_7:  #567 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #567 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #567 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #567 (line in Coconut source)
            if TYPE_CHECKING:  #567 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #567 (line in Coconut source)
                m = _coconut_sentinel  #567 (line in Coconut source)
                func = _coconut_sentinel  #567 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #567 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #567 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #567 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_62, _Iterator):  #567 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_62  #567 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_63  #567 (line in Coconut source)
                    if not _coconut_match_kwargs:  #567 (line in Coconut source)
                        _coconut_match_check_7 = True  #567 (line in Coconut source)
            if _coconut_match_check_7:  #567 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #567 (line in Coconut source)
                    m = _coconut_match_set_name_m  #567 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #567 (line in Coconut source)
                    func = _coconut_match_set_name_func  #567 (line in Coconut source)

            if _coconut_match_check_7:  #567 (line in Coconut source)

                    return _coconut_tail_call_of(_flat_items)(m, func)  #567 (line in Coconut source)

        if not _coconut_match_check_7:  #568 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #568 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #568 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #568 (line in Coconut source)
            if TYPE_CHECKING:  #568 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #568 (line in Coconut source)
                m = _coconut_sentinel  #568 (line in Coconut source)
                func = _coconut_sentinel  #568 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #568 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #568 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #568 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_64, _Iterable):  #568 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_64  #568 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_65  #568 (line in Coconut source)
                    if not _coconut_match_kwargs:  #568 (line in Coconut source)
                        _coconut_match_check_7 = True  #568 (line in Coconut source)
            if _coconut_match_check_7:  #568 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #568 (line in Coconut source)
                    m = _coconut_match_set_name_m  #568 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #568 (line in Coconut source)
                    func = _coconut_match_set_name_func  #568 (line in Coconut source)

            if _coconut_match_check_7:  #568 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(m, _flat_items(m, func))  #568 (line in Coconut source)

        if not _coconut_match_check_7:  #569 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #569 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #569 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #569 (line in Coconut source)
            if TYPE_CHECKING:  #569 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #569 (line in Coconut source)
                m = _coconut_sentinel  #569 (line in Coconut source)
                func = _coconut_sentinel  #569 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #569 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #569 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #569 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_66  #569 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_67  #569 (line in Coconut source)
                if not _coconut_match_kwargs:  #569 (line in Coconut source)
                    _coconut_match_check_7 = True  #569 (line in Coconut source)
            if _coconut_match_check_7:  #569 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #569 (line in Coconut source)
                    m = _coconut_match_set_name_m  #569 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #569 (line in Coconut source)
                    func = _coconut_match_set_name_func  #569 (line in Coconut source)

            if _coconut_match_check_7:  #569 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Monad", m)  #569 (line in Coconut source)



        if _coconut_match_check_7 is False:  #549 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bind[A, B, R, F]:', _coconut_match_args)  #549 (line in Coconut source)




@_coconut_tco  #572 (line in Coconut source)
def bindFrom(func: T.Any, m: T.Any) -> T.Any:  #572 (line in Coconut source)
    """
    bindFrom :: Monad m => (a -> m b) -> m a -> m b
    bindFrom = (=<<)
    """  #576 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, func)  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindFrom)  #572 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #580 (line in Coconut source)

@_coconut_tco  #580 (line in Coconut source)
def seqM(m1: T.Any, m2: _coconut_typevar_M_0) -> _coconut_typevar_M_0:  #580 (line in Coconut source)
    """
    seqM :: Monad m => m a -> m b -> m b
    seqM = (>>)
    """  #584 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda _: m2))  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqM)  #580 (line in Coconut source)


@_coconut_tco  #588 (line in Coconut source)
def join(mm: T.Any) -> T.Any:  #588 (line in Coconut source)
    """
    join :: Monad m => m (m a) -> m a
    -- join is overridden by the __join__ method, if there is one,
    --  and is otherwise bind(mm, id)
    """  #593 (line in Coconut source)
    if (defines)(mm, "__join__") and not (defines)(mm, "__bind__"):  #594 (line in Coconut source)
        return _coconut_tail_call_of(method(mm, "__join__"))()  #594 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mm, ident)  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #588 (line in Coconut source)


def kleisli(f: T.Any, g: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #597 (line in Coconut source)
    """
    kleisli :: Monad m => (a -> m b) -> (b -> m c) -> a -> m c
    kleisli = (>=>)
    """  #601 (line in Coconut source)
    return lambda *args, **kwargs: (bind)(f(*args, **kwargs), g)  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisli)  #597 (line in Coconut source)


@_coconut_tco  #605 (line in Coconut source)
def kleisliFrom(g: T.Any, f: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #605 (line in Coconut source)
    """
    kleisliFrom :: Monad m => (b -> m c) -> (a -> m b) -> a -> m c
    kleisliFrom = (<=<)
    """  #609 (line in Coconut source)
    return _coconut_tail_call_of(kleisli)(f, g)  #610 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisliFrom)  #605 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #613 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #613 (line in Coconut source)

@_coconut_tco  #613 (line in Coconut source)
def liftM(func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut_typevar_B_5], m: T.Any) -> T.Any:  #613 (line in Coconut source)
    """
    liftM :: Monad m => (a1 -> r) -> m a1 -> m r
    """  #616 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda x: pure(func(x))))  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM)  #613 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #620 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #620 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #620 (line in Coconut source)

@_coconut_tco  #620 (line in Coconut source)
def liftM2(func: _coconut.typing.Callable[[_coconut_typevar_A_8, _coconut_typevar_B_6], _coconut_typevar_C_2], m1: T.Any, m2: T.Any) -> T.Any:  #620 (line in Coconut source)
    """
    liftM2 :: Monad m => (a1 -> a2 -> r) -> m a1 -> m a2 -> m r
    """  #623 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda x: (bind)(m2, (lambda y: pure(func(x, y))))))  #624 (line in Coconut source)


# Semigroup and Monoid:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM2)  #620 (line in Coconut source)


if TYPE_CHECKING:  #630 (line in Coconut source)
    @_coconut_tco  #630 (line in Coconut source)
    def _mappend(x: T.Any, y: T.Any) -> T.Any:  #630 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #630 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #630 (line in Coconut source)
else:  #630 (line in Coconut source)
    @_coconut_tco  #630 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #631 (line in Coconut source)
    def _mappend(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #630 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #630 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #630 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #630 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #630 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #630 (line in Coconut source)
        if TYPE_CHECKING:  #630 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #630 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #630 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #630 (line in Coconut source)
        if not _coconut_match_check_8:  #633 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #633 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #633 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #633 (line in Coconut source)
            if TYPE_CHECKING:  #633 (line in Coconut source)
                x = _coconut_sentinel  #633 (line in Coconut source)
                y = _coconut_sentinel  #633 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #633 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #633 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #633 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_68  #633 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_69  #633 (line in Coconut source)
                if not _coconut_match_kwargs:  #633 (line in Coconut source)
                    _coconut_match_check_8 = True  #633 (line in Coconut source)
            if _coconut_match_check_8:  #633 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #633 (line in Coconut source)
                    x = _coconut_match_set_name_x  #633 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #633 (line in Coconut source)
                    y = _coconut_match_set_name_y  #633 (line in Coconut source)
            if _coconut_match_check_8 and not ((defines)(x, "__mappend__")):  #633 (line in Coconut source)
                _coconut_match_check_8 = False  #633 (line in Coconut source)

            if _coconut_match_check_8:  #633 (line in Coconut source)

                    if TYPE_CHECKING:  #633 (line in Coconut source)
                        assert (defines)(x, "__mappend__")  #633 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__mappend__"))(y)  #633 (line in Coconut source)

        if not _coconut_match_check_8:  #634 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #634 (line in Coconut source)
            if TYPE_CHECKING:  #634 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #634 (line in Coconut source)
            if _coconut_match_args_len == 2:  #634 (line in Coconut source)
                if _coconut_match_args[0] is None:  #634 (line in Coconut source)
                    if not _coconut_match_kwargs:  #634 (line in Coconut source)
                        _coconut_match_check_8 = True  #634 (line in Coconut source)

            if _coconut_match_check_8:  #634 (line in Coconut source)

                    return None  #634 (line in Coconut source)

        if not _coconut_match_check_8:  #635 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #635 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #635 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #635 (line in Coconut source)
            if TYPE_CHECKING:  #635 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #635 (line in Coconut source)
                x = _coconut_sentinel  #635 (line in Coconut source)
                y = _coconut_sentinel  #635 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #635 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #635 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #635 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_70):  #635 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_70  #635 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_71  #635 (line in Coconut source)
                    if not _coconut_match_kwargs:  #635 (line in Coconut source)
                        _coconut_match_check_8 = True  #635 (line in Coconut source)
            if _coconut_match_check_8:  #635 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #635 (line in Coconut source)
                    x = _coconut_match_set_name_x  #635 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #635 (line in Coconut source)
                    y = _coconut_match_set_name_y  #635 (line in Coconut source)
            if _coconut_match_check_8 and not (len(x) == len(y)):  #635 (line in Coconut source)
                _coconut_match_check_8 = False  #635 (line in Coconut source)

            if _coconut_match_check_8:  #635 (line in Coconut source)

                    if TYPE_CHECKING:  #635 (line in Coconut source)
                        assert len(x) == len(y)  #635 (line in Coconut source)
                    return tuple((mappend(a, b) for a, b in zip(x, y)))  #635 (line in Coconut source)

        if not _coconut_match_check_8:  #636 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #636 (line in Coconut source)
            if TYPE_CHECKING:  #636 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #636 (line in Coconut source)
            if _coconut_match_args_len == 2:  #636 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_args[0]):  #636 (line in Coconut source)
                    if not _coconut_match_kwargs:  #636 (line in Coconut source)
                        _coconut_match_check_8 = True  #636 (line in Coconut source)

            if _coconut_match_check_8:  #636 (line in Coconut source)

                    raise TypeError("mappend: tuples must have the same length")  #637 (line in Coconut source)

        if not _coconut_match_check_8:  #638 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #638 (line in Coconut source)
            if TYPE_CHECKING:  #638 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #638 (line in Coconut source)
            if _coconut_match_args_len == 2:  #638 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (bool, int, float, complex)):  #638 (line in Coconut source)
                    if not _coconut_match_kwargs:  #638 (line in Coconut source)
                        _coconut_match_check_8 = True  #638 (line in Coconut source)

            if _coconut_match_check_8:  #638 (line in Coconut source)

                    raise TypeError("numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #639 (line in Coconut source)

        if not _coconut_match_check_8:  #642 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #642 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #642 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #642 (line in Coconut source)
            if TYPE_CHECKING:  #642 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #642 (line in Coconut source)
                x = _coconut_sentinel  #642 (line in Coconut source)
                y = _coconut_sentinel  #642 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #642 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #642 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #642 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_72, (str, bytes, list)):  #642 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_72  #642 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_73  #642 (line in Coconut source)
                    if not _coconut_match_kwargs:  #642 (line in Coconut source)
                        _coconut_match_check_8 = True  #642 (line in Coconut source)
            if _coconut_match_check_8:  #642 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #642 (line in Coconut source)
                    x = _coconut_match_set_name_x  #642 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #642 (line in Coconut source)
                    y = _coconut_match_set_name_y  #642 (line in Coconut source)

            if _coconut_match_check_8:  #642 (line in Coconut source)

                    return x + y  #642 (line in Coconut source)

        if not _coconut_match_check_8:  #643 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #643 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #643 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #643 (line in Coconut source)
            if TYPE_CHECKING:  #643 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #643 (line in Coconut source)
                x = _coconut_sentinel  #643 (line in Coconut source)
                y = _coconut_sentinel  #643 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #643 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #643 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #643 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_74, (set, frozenset)):  #643 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_74  #643 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_75  #643 (line in Coconut source)
                    if not _coconut_match_kwargs:  #643 (line in Coconut source)
                        _coconut_match_check_8 = True  #643 (line in Coconut source)
            if _coconut_match_check_8:  #643 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #643 (line in Coconut source)
                    x = _coconut_match_set_name_x  #643 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #643 (line in Coconut source)
                    y = _coconut_match_set_name_y  #643 (line in Coconut source)

            if _coconut_match_check_8:  #643 (line in Coconut source)

                    return x | y  #643 (line in Coconut source)

        if not _coconut_match_check_8:  #644 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #644 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #644 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #644 (line in Coconut source)
            if TYPE_CHECKING:  #644 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #644 (line in Coconut source)
                x = _coconut_sentinel  #644 (line in Coconut source)
                y = _coconut_sentinel  #644 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #644 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #644 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #644 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_76, _Mapping):  #644 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_76  #644 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_77  #644 (line in Coconut source)
                    if not _coconut_match_kwargs:  #644 (line in Coconut source)
                        _coconut_match_check_8 = True  #644 (line in Coconut source)
            if _coconut_match_check_8:  #644 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #644 (line in Coconut source)
                    x = _coconut_match_set_name_x  #644 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #644 (line in Coconut source)
                    y = _coconut_match_set_name_y  #644 (line in Coconut source)

            if _coconut_match_check_8:  #644 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(x, (flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: y.items(), lambda: x.items()))))  #644 (line in Coconut source)

        if not _coconut_match_check_8:  #645 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #645 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #645 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #645 (line in Coconut source)
            if TYPE_CHECKING:  #645 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #645 (line in Coconut source)
                f = _coconut_sentinel  #645 (line in Coconut source)
                g = _coconut_sentinel  #645 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #645 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #645 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #645 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_78):  #645 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_78  #645 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_79  #645 (line in Coconut source)
                    if not _coconut_match_kwargs:  #645 (line in Coconut source)
                        _coconut_match_check_8 = True  #645 (line in Coconut source)
            if _coconut_match_check_8:  #645 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #645 (line in Coconut source)
                    f = _coconut_match_set_name_f  #645 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #645 (line in Coconut source)
                    g = _coconut_match_set_name_g  #645 (line in Coconut source)

            if _coconut_match_check_8:  #645 (line in Coconut source)

                    return lambda *args, **kwargs: mappend(f(*args, **kwargs), g(*args, **kwargs))  #645 (line in Coconut source)

        if not _coconut_match_check_8:  #646 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #646 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #646 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #646 (line in Coconut source)
            if TYPE_CHECKING:  #646 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #646 (line in Coconut source)
                x = _coconut_sentinel  #646 (line in Coconut source)
                y = _coconut_sentinel  #646 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #646 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #646 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #646 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_80, _Iterator):  #646 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_80  #646 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_81  #646 (line in Coconut source)
                    if not _coconut_match_kwargs:  #646 (line in Coconut source)
                        _coconut_match_check_8 = True  #646 (line in Coconut source)
            if _coconut_match_check_8:  #646 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #646 (line in Coconut source)
                    x = _coconut_match_set_name_x  #646 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #646 (line in Coconut source)
                    y = _coconut_match_set_name_y  #646 (line in Coconut source)

            if _coconut_match_check_8:  #646 (line in Coconut source)

                    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #646 (line in Coconut source)

        if not _coconut_match_check_8:  #647 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #647 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #647 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #647 (line in Coconut source)
            if TYPE_CHECKING:  #647 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #647 (line in Coconut source)
                x = _coconut_sentinel  #647 (line in Coconut source)
                y = _coconut_sentinel  #647 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #647 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #647 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #647 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_82, _Iterable):  #647 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_82  #647 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_83  #647 (line in Coconut source)
                    if not _coconut_match_kwargs:  #647 (line in Coconut source)
                        _coconut_match_check_8 = True  #647 (line in Coconut source)
            if _coconut_match_check_8:  #647 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #647 (line in Coconut source)
                    x = _coconut_match_set_name_x  #647 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #647 (line in Coconut source)
                    y = _coconut_match_set_name_y  #647 (line in Coconut source)

            if _coconut_match_check_8:  #647 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #647 (line in Coconut source)

        if not _coconut_match_check_8:  #648 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #648 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #648 (line in Coconut source)
            if TYPE_CHECKING:  #648 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #648 (line in Coconut source)
                x = _coconut_sentinel  #648 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #648 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #648 (line in Coconut source)
                if not _coconut_match_kwargs:  #648 (line in Coconut source)
                    _coconut_match_check_8 = True  #648 (line in Coconut source)
            if _coconut_match_check_8:  #648 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #648 (line in Coconut source)
                    x = _coconut_match_set_name_x  #648 (line in Coconut source)

            if _coconut_match_check_8:  #648 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Semigroup", x)  #648 (line in Coconut source)



        if _coconut_match_check_8 is False:  #630 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mappend:', _coconut_match_args)  #630 (line in Coconut source)




if TYPE_CHECKING:  #651 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #651 (line in Coconut source)
    def mappend(x: _coconut_typevar_A_9, y: _coconut_typevar_A_9) -> _coconut_typevar_A_9:  #651 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #651 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #651 (line in Coconut source)
else:  #651 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #651 (line in Coconut source)
    def mappend(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #651 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #651 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #651 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #651 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #651 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #651 (line in Coconut source)
        if TYPE_CHECKING:  #651 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #651 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #651 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #651 (line in Coconut source)
        if not _coconut_match_check_9:  #661 (line in Coconut source)
            if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], Mempty)):  #661 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #661 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #661 (line in Coconut source)
                if TYPE_CHECKING:  #661 (line in Coconut source)
                    y = _coconut_sentinel  #661 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #661 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_args[0]  #661 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #661 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_84, Mempty):  #661 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut_match_data_fields(_coconut_match_temp_84, Mempty, 'Mempty', 0)  #661 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_85  #661 (line in Coconut source)
                        if _coconut_match_temp_86 is not None:  #661 (line in Coconut source)
                            if not _coconut_match_kwargs:  #661 (line in Coconut source)
                                _coconut_match_check_9 = True  #661 (line in Coconut source)
                if _coconut_match_check_9:  #661 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #661 (line in Coconut source)
                        y = _coconut_match_set_name_y  #661 (line in Coconut source)

            if _coconut_match_check_9:  #661 (line in Coconut source)

                    return y  #661 (line in Coconut source)

        if not _coconut_match_check_9:  #662 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[1], Mempty)):  #662 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #662 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #662 (line in Coconut source)
                if TYPE_CHECKING:  #662 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #662 (line in Coconut source)
                    x = _coconut_sentinel  #662 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #662 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #662 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_args[1]  #662 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_87, Mempty):  #662 (line in Coconut source)
                        _coconut_match_temp_88 = _coconut_match_data_fields(_coconut_match_temp_87, Mempty, 'Mempty', 0)  #662 (line in Coconut source)
                        if _coconut_match_temp_88 is not None:  #662 (line in Coconut source)
                            if not _coconut_match_kwargs:  #662 (line in Coconut source)
                                _coconut_match_check_9 = True  #662 (line in Coconut source)
                if _coconut_match_check_9:  #662 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #662 (line in Coconut source)
                        x = _coconut_match_set_name_x  #662 (line in Coconut source)

            if _coconut_match_check_9:  #662 (line in Coconut source)

                    return x  #662 (line in Coconut source)

        if not _coconut_match_check_9:  #663 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #663 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #663 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #663 (line in Coconut source)
            if TYPE_CHECKING:  #663 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #663 (line in Coconut source)
                x = _coconut_sentinel  #663 (line in Coconut source)
                y = _coconut_sentinel  #663 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #663 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #663 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #663 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_89  #663 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_90  #663 (line in Coconut source)
                if not _coconut_match_kwargs:  #663 (line in Coconut source)
                    _coconut_match_check_9 = True  #663 (line in Coconut source)
            if _coconut_match_check_9:  #663 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #663 (line in Coconut source)
                    x = _coconut_match_set_name_x  #663 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #663 (line in Coconut source)
                    y = _coconut_match_set_name_y  #663 (line in Coconut source)

            if _coconut_match_check_9:  #663 (line in Coconut source)

                    return (lambda rx: _mappend(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #663 (line in Coconut source)



        if _coconut_match_check_9 is False:  #651 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mappend[A]:', _coconut_match_args)  #651 (line in Coconut source)




_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #666 (line in Coconut source)

@_coconut_tco  #666 (line in Coconut source)
def mconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut_typevar_A_10:  #666 (line in Coconut source)
    """
    mconcat :: Monoid a => [a] -> a
    """  #669 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: lambda acc, x: mappend(x, acc), 2: mempty}, 3, ())))(reversed(tuple(xs)))  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #666 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #673 (line in Coconut source)

def sconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #673 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #676 (line in Coconut source)
    return reduce(mappend, xs)  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #673 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #680 (line in Coconut source)

@_coconut_tco  #680 (line in Coconut source)
def stimes(n: int, x: _coconut_typevar_A_12) -> _coconut_typevar_A_12:  #680 (line in Coconut source)
    """
    stimes :: (Integral b, Semigroup a) => b -> a -> a
    """  #683 (line in Coconut source)
    if n <= 0:  #684 (line in Coconut source)
        raise ValueError("stimes: positive multiplier expected")  #685 (line in Coconut source)
    return _coconut_tail_call_of((sconcat))((x,) * n)  #686 (line in Coconut source)


# Alternative and MonadPlus:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimes)  #680 (line in Coconut source)


if TYPE_CHECKING:  #692 (line in Coconut source)
    @_coconut_tco  #692 (line in Coconut source)
    def _alt(x: T.Any, y: T.Any) -> T.Any:  #692 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #692 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #692 (line in Coconut source)
else:  #692 (line in Coconut source)
    @_coconut_tco  #692 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #693 (line in Coconut source)
    def _alt(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #692 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #692 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #692 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #692 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #692 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #692 (line in Coconut source)
        if TYPE_CHECKING:  #692 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #692 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #692 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #692 (line in Coconut source)
        if not _coconut_match_check_10:  #695 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #695 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #695 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #695 (line in Coconut source)
            if TYPE_CHECKING:  #695 (line in Coconut source)
                x = _coconut_sentinel  #695 (line in Coconut source)
                y = _coconut_sentinel  #695 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #695 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #695 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #695 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_91  #695 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_92  #695 (line in Coconut source)
                if not _coconut_match_kwargs:  #695 (line in Coconut source)
                    _coconut_match_check_10 = True  #695 (line in Coconut source)
            if _coconut_match_check_10:  #695 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #695 (line in Coconut source)
                    x = _coconut_match_set_name_x  #695 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #695 (line in Coconut source)
                    y = _coconut_match_set_name_y  #695 (line in Coconut source)
            if _coconut_match_check_10 and not ((defines)(x, "__alt__")):  #695 (line in Coconut source)
                _coconut_match_check_10 = False  #695 (line in Coconut source)

            if _coconut_match_check_10:  #695 (line in Coconut source)

                    if TYPE_CHECKING:  #695 (line in Coconut source)
                        assert (defines)(x, "__alt__")  #695 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__alt__"))(y)  #695 (line in Coconut source)

        if not _coconut_match_check_10:  #696 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #696 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #696 (line in Coconut source)
            if TYPE_CHECKING:  #696 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #696 (line in Coconut source)
                y = _coconut_sentinel  #696 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #696 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (Fail, Empty)):  #696 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #696 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_93  #696 (line in Coconut source)
                    if not _coconut_match_kwargs:  #696 (line in Coconut source)
                        _coconut_match_check_10 = True  #696 (line in Coconut source)
            if _coconut_match_check_10:  #696 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #696 (line in Coconut source)
                    y = _coconut_match_set_name_y  #696 (line in Coconut source)

            if _coconut_match_check_10:  #696 (line in Coconut source)

                    return y  #696 (line in Coconut source)

        if not _coconut_match_check_10:  #697 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #697 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #697 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #697 (line in Coconut source)
            if TYPE_CHECKING:  #697 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #697 (line in Coconut source)
                x = _coconut_sentinel  #697 (line in Coconut source)
                y = _coconut_sentinel  #697 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #697 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #697 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #697 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_94, Polymorphic):  #697 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_94  #697 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_95  #697 (line in Coconut source)
                    if not _coconut_match_kwargs:  #697 (line in Coconut source)
                        _coconut_match_check_10 = True  #697 (line in Coconut source)
            if _coconut_match_check_10:  #697 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #697 (line in Coconut source)
                    x = _coconut_match_set_name_x  #697 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #697 (line in Coconut source)
                    y = _coconut_match_set_name_y  #697 (line in Coconut source)

            if _coconut_match_check_10:  #697 (line in Coconut source)

                    return ByType("<|>", lambda example: alt((asTypeOf)(x, example), (asTypeOf)(y, example)))  #697 (line in Coconut source)

        if not _coconut_match_check_10:  #698 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #698 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #698 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #698 (line in Coconut source)
            if TYPE_CHECKING:  #698 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #698 (line in Coconut source)
                x = _coconut_sentinel  #698 (line in Coconut source)
                y = _coconut_sentinel  #698 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #698 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #698 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #698 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_96, (str, bytes, list, tuple)):  #698 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_96  #698 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_97  #698 (line in Coconut source)
                    if not _coconut_match_kwargs:  #698 (line in Coconut source)
                        _coconut_match_check_10 = True  #698 (line in Coconut source)
            if _coconut_match_check_10:  #698 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #698 (line in Coconut source)
                    x = _coconut_match_set_name_x  #698 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #698 (line in Coconut source)
                    y = _coconut_match_set_name_y  #698 (line in Coconut source)

            if _coconut_match_check_10:  #698 (line in Coconut source)

                    return x + y  #698 (line in Coconut source)

        if not _coconut_match_check_10:  #699 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #699 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #699 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #699 (line in Coconut source)
            if TYPE_CHECKING:  #699 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #699 (line in Coconut source)
                x = _coconut_sentinel  #699 (line in Coconut source)
                y = _coconut_sentinel  #699 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #699 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #699 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #699 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_98, _Iterator):  #699 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_98  #699 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_99  #699 (line in Coconut source)
                    if not _coconut_match_kwargs:  #699 (line in Coconut source)
                        _coconut_match_check_10 = True  #699 (line in Coconut source)
            if _coconut_match_check_10:  #699 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #699 (line in Coconut source)
                    x = _coconut_match_set_name_x  #699 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #699 (line in Coconut source)
                    y = _coconut_match_set_name_y  #699 (line in Coconut source)

            if _coconut_match_check_10:  #699 (line in Coconut source)

                    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #699 (line in Coconut source)

        if not _coconut_match_check_10:  #700 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #700 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #700 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #700 (line in Coconut source)
            if TYPE_CHECKING:  #700 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #700 (line in Coconut source)
                x = _coconut_sentinel  #700 (line in Coconut source)
                y = _coconut_sentinel  #700 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #700 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #700 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #700 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_100, _Iterable):  #700 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_100  #700 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_101  #700 (line in Coconut source)
                    if not _coconut_match_kwargs:  #700 (line in Coconut source)
                        _coconut_match_check_10 = True  #700 (line in Coconut source)
            if _coconut_match_check_10:  #700 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #700 (line in Coconut source)
                    x = _coconut_match_set_name_x  #700 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #700 (line in Coconut source)
                    y = _coconut_match_set_name_y  #700 (line in Coconut source)

            if _coconut_match_check_10:  #700 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #700 (line in Coconut source)

        if not _coconut_match_check_10:  #701 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #701 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #701 (line in Coconut source)
            if TYPE_CHECKING:  #701 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #701 (line in Coconut source)
                x = _coconut_sentinel  #701 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #701 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #701 (line in Coconut source)
                if not _coconut_match_kwargs:  #701 (line in Coconut source)
                    _coconut_match_check_10 = True  #701 (line in Coconut source)
            if _coconut_match_check_10:  #701 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #701 (line in Coconut source)
                    x = _coconut_match_set_name_x  #701 (line in Coconut source)

            if _coconut_match_check_10:  #701 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Alternative", x)  #701 (line in Coconut source)



        if _coconut_match_check_10 is False:  #692 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alt:', _coconut_match_args)  #692 (line in Coconut source)




if TYPE_CHECKING:  #704 (line in Coconut source)
    def alt(x: T.Any, y: T.Any) -> T.Any:  #704 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #704 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #704 (line in Coconut source)
else:  #704 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #704 (line in Coconut source)
    def alt(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #704 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #704 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #704 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #704 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #704 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #704 (line in Coconut source)
        if TYPE_CHECKING:  #704 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #704 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #704 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #704 (line in Coconut source)
        if not _coconut_match_check_11:  #712 (line in Coconut source)
            if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], Empty)):  #712 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #712 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #712 (line in Coconut source)
                if TYPE_CHECKING:  #712 (line in Coconut source)
                    y = _coconut_sentinel  #712 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #712 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_args[0]  #712 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #712 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_102, Empty):  #712 (line in Coconut source)
                        _coconut_match_temp_104 = _coconut_match_data_fields(_coconut_match_temp_102, Empty, 'Empty', 0)  #712 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_103  #712 (line in Coconut source)
                        if _coconut_match_temp_104 is not None:  #712 (line in Coconut source)
                            if not _coconut_match_kwargs:  #712 (line in Coconut source)
                                _coconut_match_check_11 = True  #712 (line in Coconut source)
                if _coconut_match_check_11:  #712 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #712 (line in Coconut source)
                        y = _coconut_match_set_name_y  #712 (line in Coconut source)

            if _coconut_match_check_11:  #712 (line in Coconut source)

                    return y  #712 (line in Coconut source)

        if not _coconut_match_check_11:  #713 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[1], Empty)):  #713 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #713 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #713 (line in Coconut source)
                if TYPE_CHECKING:  #713 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #713 (line in Coconut source)
                    x = _coconut_sentinel  #713 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #713 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #713 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_args[1]  #713 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_105, Empty):  #713 (line in Coconut source)
                        _coconut_match_temp_106 = _coconut_match_data_fields(_coconut_match_temp_105, Empty, 'Empty', 0)  #713 (line in Coconut source)
                        if _coconut_match_temp_106 is not None:  #713 (line in Coconut source)
                            if not _coconut_match_kwargs:  #713 (line in Coconut source)
                                _coconut_match_check_11 = True  #713 (line in Coconut source)
                if _coconut_match_check_11:  #713 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #713 (line in Coconut source)
                        x = _coconut_match_set_name_x  #713 (line in Coconut source)

            if _coconut_match_check_11:  #713 (line in Coconut source)

                    return x  #713 (line in Coconut source)

        if not _coconut_match_check_11:  #714 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #714 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #714 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #714 (line in Coconut source)
            if TYPE_CHECKING:  #714 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #714 (line in Coconut source)
                x = _coconut_sentinel  #714 (line in Coconut source)
                y = _coconut_sentinel  #714 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #714 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #714 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #714 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_107  #714 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_108  #714 (line in Coconut source)
                if not _coconut_match_kwargs:  #714 (line in Coconut source)
                    _coconut_match_check_11 = True  #714 (line in Coconut source)
            if _coconut_match_check_11:  #714 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #714 (line in Coconut source)
                    x = _coconut_match_set_name_x  #714 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #714 (line in Coconut source)
                    y = _coconut_match_set_name_y  #714 (line in Coconut source)

            if _coconut_match_check_11:  #714 (line in Coconut source)

                    return (lambda rx: _alt(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #714 (line in Coconut source)



        if _coconut_match_check_11 is False:  #704 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def alt:', _coconut_match_args)  #704 (line in Coconut source)




mplus = alt  #717 (line in Coconut source)

#: mzero :: MonadPlus m => m a
mzero: T.Any = empty  #720 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #720 (line in Coconut source)


@_coconut_tco  #723 (line in Coconut source)
def guard(cond: bool) -> T.Any:  #723 (line in Coconut source)
    """
    guard :: Alternative f => Bool -> f ()
    """  #726 (line in Coconut source)
    if cond:  #727 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #727 (line in Coconut source)
    return empty  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guard)  #723 (line in Coconut source)


@_coconut_tco  #730 (line in Coconut source)
def optional(xs: T.Any) -> T.Any:  #730 (line in Coconut source)
    """
    import Control.Applicative
    optional :: Alternative f => f a -> f (Maybe a)
    """  #734 (line in Coconut source)
    from prelude.base.types import Just  #735 (line in Coconut source)
    from prelude.base.types import nothing  #735 (line in Coconut source)
    return _coconut_tail_call_of((alt))(fmap(Just, xs), pure(nothing))  #736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #730 (line in Coconut source)


__all__ = ["bot", "Monadic", "Polymorphic", "Pure", "Fail", "Mempty", "Empty", "Deferred", "Lift", "LiftIO", "lift", "liftIO", "rebuild", "pure_as", "fail_as", "mempty_as", "empty_as", "mempty", "empty", "pure", "return_", "fail", "asTypeOf", "SupportsFmap", "fmap", "fmapConst", "fmapFlipped", "fmapConstFlipped", "void", "ap", "liftA", "liftA2", "liftA3", "seqAr", "seqAl", "apFlipped", "SupportsBind", "bind", "bindFrom", "seqM", "join", "kleisli", "kleisliFrom", "liftM", "liftM2", "mappend", "mconcat", "sconcat", "stimes", "alt", "mplus", "mzero", "guard", "optional"]  #739 (line in Coconut source)
