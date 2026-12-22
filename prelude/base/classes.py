#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe5b1ba1e

# Compiled with Coconut version 3.4.0-post_dev14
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
_coconut_header_info = ('3.4.0-post_dev14', '39', True)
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

class Generalizable():  #82 (line in Coconut source)
    """
    Base class of State, Reader, and Writer, whose actions can be used in a
    monad transformer too, as in Haskell, where modify(f) has type m ().
    """  #86 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)

    def generalize(self) -> T.Any:  #89 (line in Coconut source)
        """The same action in any monad that supports it, as a placeholder."""  #90 (line in Coconut source)
        raise NotImplementedError  #91 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #91 (line in Coconut source)

def _type_of(example: T.Any) -> type:  #94 (line in Coconut source)
    return example if (isinstance)(example, type) else type(example)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_of)  #94 (line in Coconut source)


def _is_plain_tuple(example: T.Any) -> bool:  #98 (line in Coconut source)
    return _type_of(example) is tuple  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_plain_tuple)  #98 (line in Coconut source)


def _is_function(obj: T.Any) -> bool:  #102 (line in Coconut source)
    """Whether obj should get the function (reader) instances."""  #103 (line in Coconut source)
    return callable(obj) and not (isinstance)(obj, (_Iterable, Polymorphic))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_function)  #102 (line in Coconut source)


def _is_subtype(example: T.Any, classes: _coconut.typing.Union[type, T.Tuple[type, ...]]) -> bool:  #107 (line in Coconut source)
    return (issubclass)(_type_of(example), classes)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subtype)  #107 (line in Coconut source)


if TYPE_CHECKING:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def rebuild(example: T.Any, items: _coconut.typing.Iterable[T.Any]) -> T.Any:  #111 (line in Coconut source)
        """Build a container like example (an instance or a type) holding items."""  #111 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    @_coconut_match_params('0 example, items', {"example": 'T.Any', "items": '_coconut.typing.Iterable[T.Any]', "return": 'T.Any'})  #112 (line in Coconut source)
    def rebuild(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)
        """Build a container like example (an instance or a type) holding items."""  #111 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

        if TYPE_CHECKING:  #111 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #111 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #111 (line in Coconut source)
        if not _coconut_match_check_0:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #115 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #115 (line in Coconut source)
                example = _coconut_sentinel  #115 (line in Coconut source)
                items = _coconut_sentinel  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #115 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #115 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_0  #115 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_1  #115 (line in Coconut source)
                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                    _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                example = _coconut_match_set_name_example  #115 (line in Coconut source)
                items = _coconut_match_set_name_items  #115 (line in Coconut source)
                if _is_subtype(example, str):  #115 (line in Coconut source)

                    chars = tuple(items)  #116 (line in Coconut source)
                    return "".join(chars) if all(((isinstance)(c, str) and len(c) == 1 for c in chars)) else list(chars)  #117 (line in Coconut source)
                else:  #115 (line in Coconut source)
                    _coconut_match_check_0 = False  #115 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #118 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #118 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #118 (line in Coconut source)
                example = _coconut_sentinel  #118 (line in Coconut source)
                items = _coconut_sentinel  #118 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #118 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #118 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_2  #118 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_3  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                example = _coconut_match_set_name_example  #118 (line in Coconut source)
                items = _coconut_match_set_name_items  #118 (line in Coconut source)
                if _is_subtype(example, (bytes, bytearray)):  #118 (line in Coconut source)

                    byte_values = tuple(items)  #119 (line in Coconut source)
                    if not all(((isinstance)(b, int) and 0 <= b < 256 for b in byte_values)):  #120 (line in Coconut source)
                        return list(byte_values)  #120 (line in Coconut source)
                    if _is_subtype(example, bytearray):  #120 (line in Coconut source)
                        return _coconut_tail_call_of(bytearray)(byte_values)  #120 (line in Coconut source)
                    return bytes(byte_values)  #120 (line in Coconut source)
                else:  #118 (line in Coconut source)
                    _coconut_match_check_0 = False  #118 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #125 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #125 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #125 (line in Coconut source)
                example = _coconut_sentinel  #125 (line in Coconut source)
                items = _coconut_sentinel  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #125 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #125 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  #125 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_5  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                example = _coconut_match_set_name_example  #125 (line in Coconut source)
                items = _coconut_match_set_name_items  #125 (line in Coconut source)
                if _is_subtype(example, range):  #125 (line in Coconut source)

                    return list(items)  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut_match_check_0 = False  #125 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #126 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #126 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #126 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  # type: ignore  #126 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  # type: ignore  #126 (line in Coconut source)
                example = _coconut_sentinel  # type: ignore  #126 (line in Coconut source)
                items = _coconut_sentinel  # type: ignore  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  # type: ignore  #126 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  # type: ignore  #126 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  # type: ignore  #126 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_6  # type: ignore  #126 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_7  # type: ignore  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #126 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #126 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #126 (line in Coconut source)
                example = _coconut_match_set_name_example  # type: ignore  #126 (line in Coconut source)
                items = _coconut_match_set_name_items  # type: ignore  #126 (line in Coconut source)
                if _is_subtype(example, _Mapping):  # type: ignore  #126 (line in Coconut source)

                    return _coconut_tail_call_of(_type_of(example))(items)  # type: ignore  #126 (line in Coconut source)
                else:  # type: ignore  #126 (line in Coconut source)
                    _coconut_match_check_0 = False  # type: ignore  #126 (line in Coconut source)

        if not _coconut_match_check_0:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
            if TYPE_CHECKING:  #127 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #127 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #127 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #127 (line in Coconut source)
                example = _coconut_sentinel  #127 (line in Coconut source)
                items = _coconut_sentinel  #127 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #127 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #127 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_8  #127 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_9  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)
                example = _coconut_match_set_name_example  #127 (line in Coconut source)
                items = _coconut_match_set_name_items  #127 (line in Coconut source)
                if _is_subtype(example, _Iterator) or not _is_subtype(example, _Iterable):  #127 (line in Coconut source)

                    return iter(tuple(items))  #127 (line in Coconut source)
                else:  #127 (line in Coconut source)
                    _coconut_match_check_0 = False  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #128 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #128 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #128 (line in Coconut source)
                example = _coconut_sentinel  #128 (line in Coconut source)
                items = _coconut_sentinel  #128 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #128 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #128 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_10  #128 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_11  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                example = _coconut_match_set_name_example  #128 (line in Coconut source)
                items = _coconut_match_set_name_items  #128 (line in Coconut source)

                return makedata(_type_of(example), *items, fallback_to_init=True)  #128 (line in Coconut source)



        if _coconut_match_check_0 is False:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rebuild:', _coconut_match_args)  #111 (line in Coconut source)




def is_expected(x: T.Any) -> bool:  #131 (line in Coconut source)
    """
    Whether x is a Coconut Expected. Each separately compiled Coconut package
    has its own Expected class, so this recognizes any of them by interface.
    """  #135 (line in Coconut source)
    return (isinstance)(x, Expected) or (type(x).__name__ == "Expected" and (hasattr)(x, "and_then") and (hasattr)(x, "result_or_else"))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_expected)  #131 (line in Coconut source)


def _function_value(example: T.Any) -> bool:  #143 (line in Coconut source)
    """Whether example is a function (rather than a type), for the function instances."""  #144 (line in Coconut source)
    return _is_function(example) and not (isinstance)(example, type)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_value)  #143 (line in Coconut source)


def _iterable_like(example: T.Any) -> bool:  #148 (line in Coconut source)
    """Whether example is an iterable or an iterable type, for the list instances."""  #149 (line in Coconut source)
    return (isinstance)(example, _Iterable) or _is_subtype(example, _Iterable)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iterable_like)  #148 (line in Coconut source)


if TYPE_CHECKING:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    def pure_as(x: T.Any, example: T.Any) -> T.Any:  #153 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #153 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #153 (line in Coconut source)
else:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    @_coconut_match_params('0 x, example', {"x": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #154 (line in Coconut source)
    def pure_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #153 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #153 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #153 (line in Coconut source)

        if TYPE_CHECKING:  #153 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #153 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #153 (line in Coconut source)
        if not _coconut_match_check_1:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #156 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #156 (line in Coconut source)
                x = _coconut_sentinel  #156 (line in Coconut source)
                example = _coconut_sentinel  #156 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #156 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #156 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #156 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_13  #156 (line in Coconut source)
                if not _coconut_match_kwargs:  #156 (line in Coconut source)
                    _coconut_match_check_1 = True  #156 (line in Coconut source)
            if _coconut_match_check_1:  #156 (line in Coconut source)
                x = _coconut_match_set_name_x  #156 (line in Coconut source)
                example = _coconut_match_set_name_example  #156 (line in Coconut source)
                if (defines)(example, "__pure__"):  #156 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__pure__"))(x)  #156 (line in Coconut source)
                else:  #156 (line in Coconut source)
                    _coconut_match_check_1 = False  #156 (line in Coconut source)

        if not _coconut_match_check_1:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #157 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #157 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #157 (line in Coconut source)
                x = _coconut_sentinel  #157 (line in Coconut source)
                example = _coconut_sentinel  #157 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #157 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #157 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_15):  #157 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #157 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_15  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  #157 (line in Coconut source)
                        _coconut_match_check_1 = True  #157 (line in Coconut source)
            if _coconut_match_check_1:  #157 (line in Coconut source)
                x = _coconut_match_set_name_x  #157 (line in Coconut source)
                example = _coconut_match_set_name_example  #157 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(x)  #157 (line in Coconut source)

        if not _coconut_match_check_1:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #158 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #158 (line in Coconut source)
                x = _coconut_sentinel  #158 (line in Coconut source)
                example = _coconut_sentinel  #158 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #158 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #158 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #158 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_17  #158 (line in Coconut source)
                if not _coconut_match_kwargs:  #158 (line in Coconut source)
                    _coconut_match_check_1 = True  #158 (line in Coconut source)
            if _coconut_match_check_1:  #158 (line in Coconut source)
                x = _coconut_match_set_name_x  #158 (line in Coconut source)
                example = _coconut_match_set_name_example  #158 (line in Coconut source)
                if example is Expected:  #158 (line in Coconut source)

                    return _coconut_tail_call_of(Expected)(x)  #158 (line in Coconut source)
                else:  #158 (line in Coconut source)
                    _coconut_match_check_1 = False  #158 (line in Coconut source)

        if not _coconut_match_check_1:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #159 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #159 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #159 (line in Coconut source)
                x = _coconut_sentinel  #159 (line in Coconut source)
                example = _coconut_sentinel  #159 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #159 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #159 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_19):  #159 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #159 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_19  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_1 = True  #159 (line in Coconut source)
            if _coconut_match_check_1:  #159 (line in Coconut source)
                x = _coconut_match_set_name_x  #159 (line in Coconut source)
                example = _coconut_match_set_name_example  #159 (line in Coconut source)

                return const(x)  #159 (line in Coconut source)

        if not _coconut_match_check_1:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #160 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #160 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #160 (line in Coconut source)
                x = _coconut_sentinel  #160 (line in Coconut source)
                example = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #160 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #160 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_21):  #160 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #160 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_21  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_1 = True  #160 (line in Coconut source)
            if _coconut_match_check_1:  #160 (line in Coconut source)
                x = _coconut_match_set_name_x  #160 (line in Coconut source)
                example = _coconut_match_set_name_example  #160 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, (x,))  #160 (line in Coconut source)

        if not _coconut_match_check_1:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #161 (line in Coconut source)
                example = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #161 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_22  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)
                example = _coconut_match_set_name_example  #161 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Applicative", example)  #161 (line in Coconut source)



        if _coconut_match_check_1 is False:  #153 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pure_as:', _coconut_match_args)  #153 (line in Coconut source)




if TYPE_CHECKING:  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    def fail_as(msg: str, example: T.Any) -> T.Any:  #164 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #164 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #164 (line in Coconut source)
else:  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    @_coconut_match_params('0 msg, example', {"msg": 'str', "example": 'T.Any', "return": 'T.Any'})  #165 (line in Coconut source)
    def fail_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #164 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #164 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #164 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #164 (line in Coconut source)

        if TYPE_CHECKING:  #164 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #164 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #164 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #164 (line in Coconut source)
        if not _coconut_match_check_2:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #167 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #167 (line in Coconut source)
                msg = _coconut_sentinel  #167 (line in Coconut source)
                example = _coconut_sentinel  #167 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #167 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #167 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_23  #167 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_24  #167 (line in Coconut source)
                if not _coconut_match_kwargs:  #167 (line in Coconut source)
                    _coconut_match_check_2 = True  #167 (line in Coconut source)
            if _coconut_match_check_2:  #167 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #167 (line in Coconut source)
                example = _coconut_match_set_name_example  #167 (line in Coconut source)
                if (defines)(example, "__fail__"):  #167 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__fail__"))(msg)  #167 (line in Coconut source)
                else:  #167 (line in Coconut source)
                    _coconut_match_check_2 = False  #167 (line in Coconut source)

        if not _coconut_match_check_2:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #168 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #168 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #168 (line in Coconut source)
                msg = _coconut_sentinel  #168 (line in Coconut source)
                example = _coconut_sentinel  #168 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #168 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #168 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_26):  #168 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_25  #168 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_26  #168 (line in Coconut source)
                    if not _coconut_match_kwargs:  #168 (line in Coconut source)
                        _coconut_match_check_2 = True  #168 (line in Coconut source)
            if _coconut_match_check_2:  #168 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #168 (line in Coconut source)
                example = _coconut_match_set_name_example  #168 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(error=ValueError(msg))  #168 (line in Coconut source)

        if not _coconut_match_check_2:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #169 (line in Coconut source)
            if TYPE_CHECKING:  #169 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #169 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #169 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #169 (line in Coconut source)
                msg = _coconut_sentinel  #169 (line in Coconut source)
                example = _coconut_sentinel  #169 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #169 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #169 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_27  #169 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_28  #169 (line in Coconut source)
                if not _coconut_match_kwargs:  #169 (line in Coconut source)
                    _coconut_match_check_2 = True  #169 (line in Coconut source)
            if _coconut_match_check_2:  #169 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #169 (line in Coconut source)
                example = _coconut_match_set_name_example  #169 (line in Coconut source)
                if example is Expected:  #169 (line in Coconut source)

                    return _coconut_tail_call_of(Expected)(error=ValueError(msg))  #169 (line in Coconut source)
                else:  #169 (line in Coconut source)
                    _coconut_match_check_2 = False  #169 (line in Coconut source)

        if not _coconut_match_check_2:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #170 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #170 (line in Coconut source)
                example = _coconut_sentinel  #170 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #170 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_29):  #170 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_29  #170 (line in Coconut source)
                    if not _coconut_match_kwargs:  #170 (line in Coconut source)
                        _coconut_match_check_2 = True  #170 (line in Coconut source)
            if _coconut_match_check_2:  #170 (line in Coconut source)
                example = _coconut_match_set_name_example  #170 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #170 (line in Coconut source)

        if not _coconut_match_check_2:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #171 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #171 (line in Coconut source)
                msg = _coconut_sentinel  #171 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("msg" not in _coconut_match_kwargs):  #171 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[0]  #171 (line in Coconut source)
                if not _coconut_match_kwargs:  #171 (line in Coconut source)
                    _coconut_match_check_2 = True  #171 (line in Coconut source)
            if _coconut_match_check_2:  #171 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #171 (line in Coconut source)

                raise ValueError(msg)  #172 (line in Coconut source)



        if _coconut_match_check_2 is False:  #164 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fail_as:', _coconut_match_args)  #164 (line in Coconut source)




if TYPE_CHECKING:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def mempty_as(example: T.Any) -> T.Any:  #175 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #175 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #175 (line in Coconut source)
else:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #176 (line in Coconut source)
    def mempty_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #175 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #175 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

        if TYPE_CHECKING:  #175 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #175 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #175 (line in Coconut source)
        if not _coconut_match_check_3:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #178 (line in Coconut source)
            if TYPE_CHECKING:  #178 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #178 (line in Coconut source)
                example = _coconut_sentinel  #178 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #178 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_30  #178 (line in Coconut source)
                if not _coconut_match_kwargs:  #178 (line in Coconut source)
                    _coconut_match_check_3 = True  #178 (line in Coconut source)
            if _coconut_match_check_3:  #178 (line in Coconut source)
                example = _coconut_match_set_name_example  #178 (line in Coconut source)
                if (defines)(example, "__mempty__"):  #178 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__mempty__"))()  #178 (line in Coconut source)
                else:  #178 (line in Coconut source)
                    _coconut_match_check_3 = False  #178 (line in Coconut source)

        if not _coconut_match_check_3:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
            if TYPE_CHECKING:  #179 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #179 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #179 (line in Coconut source)
                example = _coconut_sentinel  #179 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #179 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_31  #179 (line in Coconut source)
                if not _coconut_match_kwargs:  #179 (line in Coconut source)
                    _coconut_match_check_3 = True  #179 (line in Coconut source)
            if _coconut_match_check_3:  #179 (line in Coconut source)
                example = _coconut_match_set_name_example  #179 (line in Coconut source)
                if example is None or example is type(None):  #179 (line in Coconut source)

                    return None  #179 (line in Coconut source)
                else:  #179 (line in Coconut source)
                    _coconut_match_check_3 = False  #179 (line in Coconut source)

        if not _coconut_match_check_3:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
            if TYPE_CHECKING:  #180 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #180 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #180 (line in Coconut source)
                example = _coconut_sentinel  #180 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #180 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_32  #180 (line in Coconut source)
                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                    _coconut_match_check_3 = True  #180 (line in Coconut source)
            if _coconut_match_check_3:  #180 (line in Coconut source)
                example = _coconut_match_set_name_example  #180 (line in Coconut source)
                if _is_plain_tuple(example) and not (isinstance)(example, type):  #180 (line in Coconut source)

                    return tuple((mempty_as(x) for x in example))  #180 (line in Coconut source)
                else:  #180 (line in Coconut source)
                    _coconut_match_check_3 = False  #180 (line in Coconut source)

        if not _coconut_match_check_3:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            if TYPE_CHECKING:  #181 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #181 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #181 (line in Coconut source)
                example = _coconut_sentinel  #181 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #181 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_33):  #181 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_33  #181 (line in Coconut source)
                    if not _coconut_match_kwargs:  #181 (line in Coconut source)
                        _coconut_match_check_3 = True  #181 (line in Coconut source)
            if _coconut_match_check_3:  #181 (line in Coconut source)
                example = _coconut_match_set_name_example  #181 (line in Coconut source)

                return const(mempty)  #181 (line in Coconut source)

        if not _coconut_match_check_3:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if TYPE_CHECKING:  #182 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #182 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #182 (line in Coconut source)
                example = _coconut_sentinel  #182 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #182 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_34  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_3 = True  #182 (line in Coconut source)
            if _coconut_match_check_3:  #182 (line in Coconut source)
                example = _coconut_match_set_name_example  #182 (line in Coconut source)
                if _is_subtype(example, (bool, int, float, complex)):  #182 (line in Coconut source)

                    raise TypeError("numbers have multiple Monoid instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #183 (line in Coconut source)
                else:  #182 (line in Coconut source)
                    _coconut_match_check_3 = False  #182 (line in Coconut source)

        if not _coconut_match_check_3:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
            if TYPE_CHECKING:  #186 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #186 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #186 (line in Coconut source)
                example = _coconut_sentinel  #186 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #186 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_35):  #186 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_35  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_3 = True  #186 (line in Coconut source)
            if _coconut_match_check_3:  #186 (line in Coconut source)
                example = _coconut_match_set_name_example  #186 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #186 (line in Coconut source)

        if not _coconut_match_check_3:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #187 (line in Coconut source)
            if TYPE_CHECKING:  #187 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #187 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #187 (line in Coconut source)
                example = _coconut_sentinel  #187 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #187 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_36  #187 (line in Coconut source)
                if not _coconut_match_kwargs:  #187 (line in Coconut source)
                    _coconut_match_check_3 = True  #187 (line in Coconut source)
            if _coconut_match_check_3:  #187 (line in Coconut source)
                example = _coconut_match_set_name_example  #187 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Monoid", example)  #187 (line in Coconut source)



        if _coconut_match_check_3 is False:  #175 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mempty_as:', _coconut_match_args)  #175 (line in Coconut source)




if TYPE_CHECKING:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    def empty_as(example: T.Any) -> T.Any:  #190 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #190 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #190 (line in Coconut source)
else:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #191 (line in Coconut source)
    def empty_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #190 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #190 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #190 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #190 (line in Coconut source)

        if TYPE_CHECKING:  #190 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #190 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #190 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #190 (line in Coconut source)
        if not _coconut_match_check_4:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
            if TYPE_CHECKING:  #193 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #193 (line in Coconut source)
                example = _coconut_sentinel  #193 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #193 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_37  #193 (line in Coconut source)
                if not _coconut_match_kwargs:  #193 (line in Coconut source)
                    _coconut_match_check_4 = True  #193 (line in Coconut source)
            if _coconut_match_check_4:  #193 (line in Coconut source)
                example = _coconut_match_set_name_example  #193 (line in Coconut source)
                if (defines)(example, "__empty__"):  #193 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__empty__"))()  #193 (line in Coconut source)
                else:  #193 (line in Coconut source)
                    _coconut_match_check_4 = False  #193 (line in Coconut source)

        if not _coconut_match_check_4:  #194 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #194 (line in Coconut source)
            if TYPE_CHECKING:  #194 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #194 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #194 (line in Coconut source)
                example = _coconut_sentinel  #194 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #194 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_38):  #194 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_38  #194 (line in Coconut source)
                    if not _coconut_match_kwargs:  #194 (line in Coconut source)
                        _coconut_match_check_4 = True  #194 (line in Coconut source)
            if _coconut_match_check_4:  #194 (line in Coconut source)
                example = _coconut_match_set_name_example  #194 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #194 (line in Coconut source)

        if not _coconut_match_check_4:  #195 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #195 (line in Coconut source)
            if TYPE_CHECKING:  #195 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #195 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #195 (line in Coconut source)
                example = _coconut_sentinel  #195 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #195 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #195 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_39  #195 (line in Coconut source)
                if not _coconut_match_kwargs:  #195 (line in Coconut source)
                    _coconut_match_check_4 = True  #195 (line in Coconut source)
            if _coconut_match_check_4:  #195 (line in Coconut source)
                example = _coconut_match_set_name_example  #195 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Alternative", example)  #195 (line in Coconut source)



        if _coconut_match_check_4 is False:  #190 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def empty_as:', _coconut_match_args)  #190 (line in Coconut source)




class Pure(_coconut.collections.namedtuple("Pure", ('val',)), Polymorphic):  #198 (line in Coconut source)
    """
    pure(x) before it knows what Applicative it's in;
    resolved using the __pure__ method (see asTypeOf)
    """  #202 (line in Coconut source)

    __slots__ = ()  #198 (line in Coconut source)
    _coconut_is_data = True  #198 (line in Coconut source)
    __match_args__ = ('val',)  #198 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #198 (line in Coconut source)
    def __eq__(self, other):  #198 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #198 (line in Coconut source)
    def __hash__(self):  #198 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #198 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #198 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #198 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #198 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (val,) = _coconut.data_field_getters(1)  #198 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #198 (line in Coconut source)

    @_coconut_tco  #204 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #204 (line in Coconut source)
        return _coconut_tail_call_of(pure_as)(self.val, example)  #205 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #207 (line in Coconut source)
        return Pure(func(self.val))  #208 (line in Coconut source)


    @_coconut_tco  #210 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #210 (line in Coconut source)
        return _coconut_tail_call_of(func)(self.val)  #211 (line in Coconut source)


    def __call__(self, *args: T.Any, **kwargs: T.Any) -> T.Any:  #213 (line in Coconut source)
        """pure in the function (reader) Applicative ignores its argument"""  #214 (line in Coconut source)
        return self.val  #215 (line in Coconut source)


    def __repr__(self) -> str:  #217 (line in Coconut source)
        return "pure(" + repr(self.val) + ")"  #218 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #218 (line in Coconut source)

class Fail(_coconut.collections.namedtuple("Fail", ('msg',)), Polymorphic):  #221 (line in Coconut source)
    """
    fail(msg) before it knows what MonadFail it's in;
    resolved using the __fail__ method (see asTypeOf)
    """  #225 (line in Coconut source)

    __slots__ = ()  #221 (line in Coconut source)
    _coconut_is_data = True  #221 (line in Coconut source)
    __match_args__ = ('msg',)  #221 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #221 (line in Coconut source)
    def __eq__(self, other):  #221 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #221 (line in Coconut source)
    def __hash__(self):  #221 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #221 (line in Coconut source)
    if not TYPE_CHECKING:  #221 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #221 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #221 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #221 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #221 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #221 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #221 (line in Coconut source)

    @_coconut_tco  #227 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #227 (line in Coconut source)
        return _coconut_tail_call_of(fail_as)(self.msg, example)  #228 (line in Coconut source)


    def __bool__(self) -> bool:  #230 (line in Coconut source)
        return False  #230 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #232 (line in Coconut source)
        return self  #232 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #234 (line in Coconut source)
        return self  #234 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #236 (line in Coconut source)
        return ()  #236 (line in Coconut source)


    def __repr__(self) -> str:  #238 (line in Coconut source)
        return "fail(" + repr(self.msg) + ")"  #239 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #239 (line in Coconut source)

class Deferred(_coconut.collections.namedtuple("Deferred", ('inner', 'op')), Polymorphic):  #242 (line in Coconut source)
    """
    The result of fmap or bind on a placeholder that can't be applied until
    the placeholder's type is known (like lift(m) or liftIO(io)); resolving
    it resolves inner and then applies op.
    """  #247 (line in Coconut source)

    __slots__ = ()  #242 (line in Coconut source)
    _coconut_is_data = True  #242 (line in Coconut source)
    __match_args__ = ('inner', 'op')  #242 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #242 (line in Coconut source)
    def __eq__(self, other):  #242 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #242 (line in Coconut source)
    def __hash__(self):  #242 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #242 (line in Coconut source)
    if not TYPE_CHECKING:  #242 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #242 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #242 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #242 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #242 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, op,) = _coconut.data_field_getters(2)  #242 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #242 (line in Coconut source)

    @_coconut_tco  #249 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #249 (line in Coconut source)
        return _coconut_tail_call_of(self.op)((asTypeOf)(self.inner, example))  #250 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #252 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #253 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #255 (line in Coconut source)
        return Deferred(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #256 (line in Coconut source)


    def __repr__(self) -> str:  #258 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #258 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #258 (line in Coconut source)

class ByType(_coconut.collections.namedtuple("ByType", ('name', 'at')), Polymorphic):  #261 (line in Coconut source)
    """
    A class method's result before its type is known, for methods that the
    prelude looks up with a function: at(example) gives it at a type.
    """  #265 (line in Coconut source)

    __slots__ = ()  #261 (line in Coconut source)
    _coconut_is_data = True  #261 (line in Coconut source)
    __match_args__ = ('name', 'at')  #261 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #261 (line in Coconut source)
    def __eq__(self, other):  #261 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #261 (line in Coconut source)
    def __hash__(self):  #261 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #261 (line in Coconut source)
    if not TYPE_CHECKING:  #261 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #261 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #261 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #261 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #261 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, at,) = _coconut.data_field_getters(2)  #261 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #261 (line in Coconut source)

    @_coconut_tco  #267 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #267 (line in Coconut source)
        return _coconut_tail_call_of(self.at)(example)  #268 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #270 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #271 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #273 (line in Coconut source)
        return Deferred(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #274 (line in Coconut source)


    def __repr__(self) -> str:  #276 (line in Coconut source)
        return "<{_coconut_format_0}>".format(_coconut_format_0=(self.name))  #276 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #276 (line in Coconut source)

class Lift(_coconut.collections.namedtuple("Lift", ('m',)), Polymorphic):  #279 (line in Coconut source)
    """
    lift(m) before it knows what monad transformer it's lifting into;
    resolved using the __lift__ method (see asTypeOf)
    """  #283 (line in Coconut source)

    __slots__ = ()  #279 (line in Coconut source)
    _coconut_is_data = True  #279 (line in Coconut source)
    __match_args__ = ('m',)  #279 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #279 (line in Coconut source)
    def __eq__(self, other):  #279 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #279 (line in Coconut source)
    def __hash__(self):  #279 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #279 (line in Coconut source)
    if not TYPE_CHECKING:  #279 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #279 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #279 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #279 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #279 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #279 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #279 (line in Coconut source)

    @_coconut_tco  #285 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #285 (line in Coconut source)
        if (defines)(example, "__lift__"):  #286 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__lift__"))(self.m)  #286 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadTrans", example)  #286 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #288 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #289 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #291 (line in Coconut source)
        return Deferred(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #292 (line in Coconut source)


    def __repr__(self) -> str:  #294 (line in Coconut source)
        return "lift(" + repr(self.m) + ")"  #294 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #294 (line in Coconut source)

class LiftIO(_coconut.collections.namedtuple("LiftIO", ('io',)), Polymorphic):  #297 (line in Coconut source)
    """
    liftIO(io) before it knows what monad it's lifting into;
    resolved using the __liftIO__ method (see asTypeOf)
    """  #301 (line in Coconut source)

    __slots__ = ()  #297 (line in Coconut source)
    _coconut_is_data = True  #297 (line in Coconut source)
    __match_args__ = ('io',)  #297 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #297 (line in Coconut source)
    def __eq__(self, other):  #297 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #297 (line in Coconut source)
    def __hash__(self):  #297 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #297 (line in Coconut source)
    if not TYPE_CHECKING:  #297 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #297 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #297 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #297 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #297 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (io,) = _coconut.data_field_getters(1)  #297 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #297 (line in Coconut source)

    @_coconut_tco  #303 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #303 (line in Coconut source)
        if (defines)(example, "__liftIO__"):  #304 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__liftIO__"))(self.io)  #304 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadIO", example)  #304 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #306 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #307 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #309 (line in Coconut source)
        return Deferred(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #310 (line in Coconut source)


    def __repr__(self) -> str:  #312 (line in Coconut source)
        return "liftIO(" + repr(self.io) + ")"  #312 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #312 (line in Coconut source)

def lift(m: T.Any) -> T.Any:  #315 (line in Coconut source)
    """
    lift :: (MonadTrans t, Monad m) => m a -> t m a
    -- lift is overridden by the static __lift__ method of monad transformers
    """  #319 (line in Coconut source)
    return Lift(m)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift)  #315 (line in Coconut source)


def liftIO(io: T.Any) -> T.Any:  #323 (line in Coconut source)
    """
    liftIO :: MonadIO m => IO a -> m a
    -- liftIO is overridden by the static __liftIO__ method (which IO and
    --  the monad transformers define)
    """  #328 (line in Coconut source)
    return LiftIO(io)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIO)  #323 (line in Coconut source)


class Mempty(_coconut.collections.namedtuple("Mempty", ()), Polymorphic):  #332 (line in Coconut source)
    """
    mempty before it knows what Monoid it's in;
    resolved using the __mempty__ method (see asTypeOf)
    """  #336 (line in Coconut source)

    __slots__ = ()  #332 (line in Coconut source)
    _coconut_is_data = True  #332 (line in Coconut source)
    __match_args__ = ()  #332 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #332 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #332 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #332 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #332 (line in Coconut source)
    def __eq__(self, other):  #332 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #332 (line in Coconut source)
    def __hash__(self):  #332 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #332 (line in Coconut source)
    if not TYPE_CHECKING:  #332 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #332 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #332 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #332 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #332 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #332 (line in Coconut source)

    @_coconut_tco  #338 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #338 (line in Coconut source)
        return _coconut_tail_call_of(mempty_as)(example)  #339 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> T.Any:  #341 (line in Coconut source)
        return other  #341 (line in Coconut source)


    def __repr__(self) -> str:  #343 (line in Coconut source)
        return "mempty"  #343 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #343 (line in Coconut source)

class Empty(_coconut.collections.namedtuple("Empty", ()), Polymorphic):  #346 (line in Coconut source)
    """
    empty before it knows what Alternative it's in;
    resolved using the __empty__ method (see asTypeOf)
    """  #350 (line in Coconut source)

    __slots__ = ()  #346 (line in Coconut source)
    _coconut_is_data = True  #346 (line in Coconut source)
    __match_args__ = ()  #346 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #346 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #346 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #346 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #346 (line in Coconut source)
    def __eq__(self, other):  #346 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #346 (line in Coconut source)
    def __hash__(self):  #346 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #346 (line in Coconut source)
    if not TYPE_CHECKING:  #346 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #346 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #346 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #346 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #346 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #346 (line in Coconut source)

    @_coconut_tco  #352 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #352 (line in Coconut source)
        return _coconut_tail_call_of(empty_as)(example)  #353 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #355 (line in Coconut source)
        return self  #355 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #357 (line in Coconut source)
        return self  #357 (line in Coconut source)


    def __alt__(self, other: T.Any) -> T.Any:  #359 (line in Coconut source)
        return other  #359 (line in Coconut source)


    def __repr__(self) -> str:  #361 (line in Coconut source)
        return "empty"  #361 (line in Coconut source)


#: mempty :: Monoid a => a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #361 (line in Coconut source)

mempty: T.Any = Mempty()  #365 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #365 (line in Coconut source)

#: empty :: Alternative f => f a
empty: T.Any = Empty()  #368 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #368 (line in Coconut source)


def pure(x: T.Any) -> T.Any:  #371 (line in Coconut source)
    """
    pure :: Applicative f => a -> f a
    -- pure is overridden by the __pure__ method;
    --  until it meets a value of a concrete Applicative,
    --  pure(x) is a placeholder that acts like any Applicative
    """  #377 (line in Coconut source)
    return Pure(x)  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure)  #371 (line in Coconut source)


return_ = pure  #381 (line in Coconut source)


def fail(msg: str) -> T.Any:  #384 (line in Coconut source)
    """
    fail :: MonadFail m => String -> m a
    -- fail is overridden by the __fail__ method
    """  #388 (line in Coconut source)
    return Fail(msg)  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail)  #384 (line in Coconut source)


_RESOLUTION_LIMIT = 8  #392 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def _resolve(x: T.Any, y: T.Any, depth: int=0) -> T.Any:  #395 (line in Coconut source)
    while True:  #395 (line in Coconut source)
        if depth < _RESOLUTION_LIMIT and (isinstance)(x, Polymorphic) and not (isinstance)(y, Polymorphic):  #396 (line in Coconut source)
            try:  #397 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #397 (line in Coconut source)
            except _coconut.NameError:  #397 (line in Coconut source)
                _coconut_tre_check_0 = False  #397 (line in Coconut source)
            if _coconut_tre_check_0:  #397 (line in Coconut source)
                (x, y, depth,) = (x.resolve_as(y), y, depth + 1,)  #397 (line in Coconut source)
                continue  #397 (line in Coconut source)
            else:  #397 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.resolve_as(y), y, depth + 1)  #397 (line in Coconut source)

        if (isinstance)(x, Generalizable) and not (isinstance)(y, type(x)) and (defines)(y, "__lift__"):  #398 (line in Coconut source)
            try:  #399 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #399 (line in Coconut source)
            except _coconut.NameError:  #399 (line in Coconut source)
                _coconut_tre_check_0 = False  #399 (line in Coconut source)
            if _coconut_tre_check_0:  #399 (line in Coconut source)
                (x, y, depth,) = (x.generalize(), y, depth,)  #399 (line in Coconut source)
                continue  #399 (line in Coconut source)
            else:  #399 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.generalize(), y, depth)  #399 (line in Coconut source)

        return x  #400 (line in Coconut source)
        return None  #395 (line in Coconut source)


_coconut_recursive_func_0 = _resolve  #395 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve)  #395 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #403 (line in Coconut source)

@_coconut_tco  #403 (line in Coconut source)
def asTypeOf(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #403 (line in Coconut source)
    """
    asTypeOf :: a -> a -> a
    -- asTypeOf(x, y) is x, but with the placeholders pure(...), fail(...),
    --  mempty, and empty resolved to the type of y
    """  #408 (line in Coconut source)
    return _coconut_tail_call_of(_resolve)(x, y)  #409 (line in Coconut source)


# Functor:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTypeOf)  #403 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #415 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #415 (line in Coconut source)
class SupportsFmap(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #415 (line in Coconut source)
    """Anything with an __fmap__ method."""  #416 (line in Coconut source)
    def __fmap__(self, func: _coconut_typevar_F_0, /) -> _coconut_typevar_R_0:  #417 (line in Coconut source)
        return bot  #417 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #417 (line in Coconut source)

if TYPE_CHECKING:  #420 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #420 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #420 (line in Coconut source)
    _coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #420 (line in Coconut source)
    _coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #420 (line in Coconut source)
    @_coconut.typing.overload  #420 (line in Coconut source)
    @_coconut_tco  #420 (line in Coconut source)
    def fmap(func: _coconut_typevar_F_1, obj: SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #420 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #420 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #420 (line in Coconut source)
    @_coconut.typing.overload  #420 (line in Coconut source)
    @_coconut_tco  #420 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0], obj: SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0], _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #420 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #420 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #420 (line in Coconut source)
    @_coconut.typing.overload  #420 (line in Coconut source)
    @_coconut_tco  #420 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0], obj: _coconut.typing.Sequence[_coconut_typevar_A_2]) -> _coconut.typing.Sequence[_coconut_typevar_B_0]:  #420 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #420 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #420 (line in Coconut source)
    @_coconut.typing.overload  #420 (line in Coconut source)
    @_coconut_tco  #420 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[str], str], obj: str) -> str:  #420 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #420 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #420 (line in Coconut source)
    @_coconut.typing.overload  #420 (line in Coconut source)
    @_coconut_tco  #420 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0], obj: T.Tuple[_coconut_typevar_A_2, ...]) -> T.Tuple[_coconut_typevar_B_0, ...]:  #420 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #420 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #420 (line in Coconut source)
    @_coconut.typing.overload  #420 (line in Coconut source)
    @_coconut_tco  #420 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0], obj: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #420 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #420 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #420 (line in Coconut source)
    @_coconut.typing.overload  #420 (line in Coconut source)
    @_coconut_tco  #420 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0], obj: _coconut.typing.Callable[..., _coconut_typevar_A_2]) -> _coconut.typing.Callable[..., _coconut_typevar_B_0]:  #420 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #420 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #420 (line in Coconut source)
    @_coconut.typing.overload  #420 (line in Coconut source)
    @_coconut_tco  #420 (line in Coconut source)
    def fmap(func: T.Any, obj: T.Any) -> T.Any:  #420 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #420 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #420 (line in Coconut source)
    @_coconut_tco  #420 (line in Coconut source)
    def fmap(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #420 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #420 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #420 (line in Coconut source)
else:  #420 (line in Coconut source)
    @_coconut_tco  #420 (line in Coconut source)
    @_coconut_match_params('0 func, obj')  #425 (line in Coconut source)
    def fmap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #420 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #420 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #420 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #420 (line in Coconut source)

        if TYPE_CHECKING:  #420 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #420 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #420 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #420 (line in Coconut source)
        if not _coconut_match_check_5:  #435 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #435 (line in Coconut source)
            if TYPE_CHECKING:  #435 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #435 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #435 (line in Coconut source)
                func = _coconut_sentinel  #435 (line in Coconut source)
                obj = _coconut_sentinel  #435 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #435 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #435 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #435 (line in Coconut source)
                if (declares)(_coconut_match_temp_41, "__fmap__"):  #435 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_40  #435 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_41  #435 (line in Coconut source)
                    if not _coconut_match_kwargs:  #435 (line in Coconut source)
                        _coconut_match_check_5 = True  #435 (line in Coconut source)
            if _coconut_match_check_5:  #435 (line in Coconut source)
                func = _coconut_match_set_name_func  #435 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #435 (line in Coconut source)

                return _coconut_tail_call_of(method(obj, "__fmap__"))(func)  #435 (line in Coconut source)

        if not _coconut_match_check_5:  #436 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #436 (line in Coconut source)
            if TYPE_CHECKING:  #436 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #436 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #436 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #436 (line in Coconut source)
                func = _coconut_sentinel  #436 (line in Coconut source)
                obj = _coconut_sentinel  #436 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #436 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #436 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #436 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_43):  #436 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_42  #436 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_43  #436 (line in Coconut source)
                    if not _coconut_match_kwargs:  #436 (line in Coconut source)
                        _coconut_match_check_5 = True  #436 (line in Coconut source)
            if _coconut_match_check_5:  #436 (line in Coconut source)
                func = _coconut_match_set_name_func  #436 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #436 (line in Coconut source)
                if not (defines)(obj, "__fmap__"):  #436 (line in Coconut source)
# (a String is a list of Chars, so this gives back a str only for Char results,
                    return _coconut_forward_compose(obj, func)  #436 (line in Coconut source)

#  where Coconut's fmap would join longer strs or raise on anything else)
                else:  #436 (line in Coconut source)
                    _coconut_match_check_5 = False  #436 (line in Coconut source)

        if not _coconut_match_check_5:  #439 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #439 (line in Coconut source)
            if TYPE_CHECKING:  #439 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #439 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #439 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #439 (line in Coconut source)
                func = _coconut_sentinel  #439 (line in Coconut source)
                obj = _coconut_sentinel  #439 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #439 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #439 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #439 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_45, (str, bytes, bytearray)):  #439 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_44  #439 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_45  #439 (line in Coconut source)
                    if not _coconut_match_kwargs:  #439 (line in Coconut source)
                        _coconut_match_check_5 = True  #439 (line in Coconut source)
            if _coconut_match_check_5:  #439 (line in Coconut source)
                func = _coconut_match_set_name_func  #439 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #439 (line in Coconut source)
# (Coconut's fmap maps a Mapping's items and rebuilds it; Haskell's maps its values)
                return _coconut_tail_call_of(rebuild)(obj, map(func, obj))  #439 (line in Coconut source)


        if not _coconut_match_check_5:  #441 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #441 (line in Coconut source)
            if TYPE_CHECKING:  #441 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #441 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #441 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #441 (line in Coconut source)
                func = _coconut_sentinel  #441 (line in Coconut source)
                obj = _coconut_sentinel  #441 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #441 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #441 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #441 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_47, _Mapping):  #441 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_46  #441 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_47  #441 (line in Coconut source)
                    if not _coconut_match_kwargs:  #441 (line in Coconut source)
                        _coconut_match_check_5 = True  #441 (line in Coconut source)
            if _coconut_match_check_5:  #441 (line in Coconut source)
                func = _coconut_match_set_name_func  #441 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #441 (line in Coconut source)
                if not (defines)(obj, "__fmap__"):  #441 (line in Coconut source)

                    if TYPE_CHECKING:  #442 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #442 (line in Coconut source)
                    else:  #442 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #442 (line in Coconut source)
                        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #442 (line in Coconut source)
                            _coconut_match_check_6 = False  #442 (line in Coconut source)
                            if TYPE_CHECKING:  #442 (line in Coconut source)
                                _coconut_match_set_name_k = _coconut_sentinel  #442 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_sentinel  #442 (line in Coconut source)
                                k = _coconut_sentinel  #442 (line in Coconut source)
                                v = _coconut_sentinel  #442 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #442 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #442 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #442 (line in Coconut source)
                                _coconut_match_temp_48 = _coconut_match_args[0]  #442 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_48) == 2):  #442 (line in Coconut source)
                                    _coconut_match_set_name_k = _coconut_match_temp_48[0]  #442 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_48[1]  #442 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #442 (line in Coconut source)
                                        _coconut_match_check_6 = True  #442 (line in Coconut source)
                            if _coconut_match_check_6:  #442 (line in Coconut source)
                                k = _coconut_match_set_name_k  #442 (line in Coconut source)
                                v = _coconut_match_set_name_v  #442 (line in Coconut source)
                            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #442 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, obj `isinstance` _Mapping if not obj `defines` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #442 (line in Coconut source)
                            if _coconut_match_check_6 is False:  #442 (line in Coconut source)
                                raise _coconut_FunctionMatchError('case(func, obj `isinstance` _Mapping if not obj `defines` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)', _coconut_match_args)  #442 (line in Coconut source)
                            return (k, func(v))  #442 (line in Coconut source)

                    return _coconut_tail_call_of(_builtin_fmap)((((lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), obj)  #441 (line in Coconut source)
                else:  #441 (line in Coconut source)
                    _coconut_match_check_5 = False  #441 (line in Coconut source)

        if not _coconut_match_check_5:  #442 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #442 (line in Coconut source)
            if TYPE_CHECKING:  #442 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #442 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #442 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #442 (line in Coconut source)
                func = _coconut_sentinel  #442 (line in Coconut source)
                obj = _coconut_sentinel  #442 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #442 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #442 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #442 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_49  #442 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_50  #442 (line in Coconut source)
                if not _coconut_match_kwargs:  #442 (line in Coconut source)
                    _coconut_match_check_5 = True  #442 (line in Coconut source)
            if _coconut_match_check_5:  #442 (line in Coconut source)
                func = _coconut_match_set_name_func  #442 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #442 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_fmap)(func, obj)  #442 (line in Coconut source)



        if _coconut_match_check_5 is False:  #420 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\fmap[A, B, R, F]:', _coconut_match_args)  #420 (line in Coconut source)




@_coconut_tco  #445 (line in Coconut source)
def fmapConst(x: T.Any, obj: T.Any) -> T.Any:  #445 (line in Coconut source)
    """
    fmapConst :: Functor f => a -> f b -> f a
    fmapConst = (<$)
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(x), obj)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConst)  #445 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def fmapFlipped(obj: T.Any, func: T.Any) -> T.Any:  #453 (line in Coconut source)
    """
    import Data.Functor
    fmapFlipped :: Functor f => f a -> (a -> b) -> f b
    fmapFlipped = (<&>)
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, obj)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapFlipped)  #453 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def fmapConstFlipped(obj: T.Any, x: T.Any) -> T.Any:  #462 (line in Coconut source)
    """
    import Data.Functor
    fmapConstFlipped :: Functor f => f a -> b -> f b
    fmapConstFlipped = ($>)
    """  #467 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)(x, obj)  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConstFlipped)  #462 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def void(obj: T.Any) -> T.Any:  #471 (line in Coconut source)
    """
    import Data.Functor
    void :: Functor f => f a -> f ()
    """  #475 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)((), obj)  #476 (line in Coconut source)


# Applicative:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(void)  #471 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def ap(fs: T.Any, xs: T.Any) -> T.Any:  #482 (line in Coconut source)
    """
    ap :: Applicative f => f (a -> b) -> f a -> f b
    ap = (<*>)
    -- ap is overridden by the __ap__ method;
    --  the default implementation uses bind and fmap
    """  #488 (line in Coconut source)
    resolved_fs = (asTypeOf)(fs, xs)  #489 (line in Coconut source)
    resolved_xs = (asTypeOf)(xs, resolved_fs)  #490 (line in Coconut source)
    if (defines)(resolved_fs, "__ap__"):  #491 (line in Coconut source)
        return _coconut_tail_call_of(method(resolved_fs, "__ap__"))(resolved_xs)  #492 (line in Coconut source)
    return _coconut_tail_call_of((bind))(resolved_fs, (lambda f: fmap(f, resolved_xs)))  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap)  #482 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #496 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #496 (line in Coconut source)

@_coconut_tco  #496 (line in Coconut source)
def liftA(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_1], xs: T.Any) -> T.Any:  #496 (line in Coconut source)
    """
    liftA :: Applicative f => (a -> b) -> f a -> f b
    """  #499 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, xs)  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA)  #496 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #503 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #503 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #503 (line in Coconut source)

@_coconut_tco  #503 (line in Coconut source)
def liftA2(func: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_B_2], _coconut_typevar_C_0], xs: T.Any, ys: T.Any) -> T.Any:  #503 (line in Coconut source)
    """
    liftA2 :: Applicative f => (a -> b -> c) -> f a -> f b -> f c
    -- func should be a two-argument (uncurried) function
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of((ap))(fmap(_coconut_partial(_coconut_partial, func), xs), ys)  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2)  #503 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #511 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #511 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #511 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #511 (line in Coconut source)

@_coconut_tco  #511 (line in Coconut source)
def liftA3(func: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_B_3, _coconut_typevar_C_1], _coconut_typevar_D_0], xs: T.Any, ys: T.Any, zs: T.Any) -> T.Any:  #511 (line in Coconut source)
    """
    liftA3 :: Applicative f => (a -> b -> c -> d) -> f a -> f b -> f c -> f d
    """  #514 (line in Coconut source)
    return _coconut_tail_call_of((ap))((ap)(fmap(lambda x: lambda y: lambda z: func(x, y, z), xs), ys), zs)  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA3)  #511 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def seqAr(xs: T.Any, ys: T.Any) -> T.Any:  #518 (line in Coconut source)
    """
    seqAr :: Applicative f => f a -> f b -> f b
    seqAr = (*>)
    """  #522 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda _, y: y, xs, ys)  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAr)  #518 (line in Coconut source)


@_coconut_tco  #526 (line in Coconut source)
def seqAl(xs: T.Any, ys: T.Any) -> T.Any:  #526 (line in Coconut source)
    """
    seqAl :: Applicative f => f a -> f b -> f a
    seqAl = (<*)
    """  #530 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda x, _: x, xs, ys)  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAl)  #526 (line in Coconut source)


@_coconut_tco  #534 (line in Coconut source)
def _apply_to(x: T.Any, f: T.Any) -> T.Any:  #534 (line in Coconut source)
    return _coconut_tail_call_of(f)(x)  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_to)  #534 (line in Coconut source)


@_coconut_tco  #537 (line in Coconut source)
def apFlipped(xs: T.Any, fs: T.Any) -> T.Any:  #537 (line in Coconut source)
    """
    apFlipped :: Applicative f => f a -> f (a -> b) -> f b
    apFlipped = (<**>)
    """  #541 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(_apply_to, xs, fs)  #542 (line in Coconut source)


# Monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apFlipped)  #537 (line in Coconut source)


_coconut_typevar_F_2 = _coconut.typing.TypeVar("_coconut_typevar_F_2", infer_variance=True)  #548 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #548 (line in Coconut source)
class SupportsBind(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_2, _coconut_typevar_R_2]):  #548 (line in Coconut source)
    """Anything with a __bind__ method."""  #549 (line in Coconut source)
    def __bind__(self, func: _coconut_typevar_F_2, /) -> _coconut_typevar_R_2:  #550 (line in Coconut source)
        return bot  #550 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #550 (line in Coconut source)

def _flat_items(m: T.Any, func: T.Any) -> T.Iterator[T.Any]:  #553 (line in Coconut source)
    return (y for x in m for y in (_foldable_items)(((asTypeOf)(func(x), m))))  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat_items)  #553 (line in Coconut source)


@_coconut_tco  #557 (line in Coconut source)
def _foldable_items(xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #557 (line in Coconut source)
    if (defines)(xs, "__toList__"):  #558 (line in Coconut source)
        return _coconut_tail_call_of(method(xs, "__toList__"))()  #558 (line in Coconut source)
    return xs  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldable_items)  #557 (line in Coconut source)


def _is_polymorphic_monad(m: T.Any) -> bool:  #561 (line in Coconut source)
    return (isinstance)(m, Polymorphic) and (defines)(m, "__bind__")  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_polymorphic_monad)  #561 (line in Coconut source)


if TYPE_CHECKING:  #565 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #565 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #565 (line in Coconut source)
    _coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #565 (line in Coconut source)
    _coconut_typevar_F_3 = _coconut.typing.TypeVar("_coconut_typevar_F_3", infer_variance=True)  #565 (line in Coconut source)
    @_coconut.typing.overload  #565 (line in Coconut source)
    @_coconut_tco  #565 (line in Coconut source)
    def bind(m: SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], func: _coconut_typevar_F_3) -> _coconut_typevar_R_3:  #565 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #565 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #565 (line in Coconut source)
    @_coconut.typing.overload  #565 (line in Coconut source)
    @_coconut_tco  #565 (line in Coconut source)
    def bind(m: _coconut.typing.Sequence[_coconut_typevar_A_6], func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut.typing.Sequence[_coconut_typevar_B_4]]) -> _coconut.typing.Sequence[_coconut_typevar_B_4]:  #565 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #565 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #565 (line in Coconut source)
    @_coconut.typing.overload  #565 (line in Coconut source)
    @_coconut_tco  #565 (line in Coconut source)
    def bind(m: T.Tuple[_coconut_typevar_A_6, ...], func: _coconut.typing.Callable[[_coconut_typevar_A_6], T.Tuple[_coconut_typevar_B_4, ...]]) -> T.Tuple[_coconut_typevar_B_4, ...]:  #565 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #565 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #565 (line in Coconut source)
    @_coconut.typing.overload  #565 (line in Coconut source)
    @_coconut_tco  #565 (line in Coconut source)
    def bind(m: T.Any, func: T.Any) -> T.Any:  #565 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #565 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #565 (line in Coconut source)
    @_coconut_tco  #565 (line in Coconut source)
    def bind(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #565 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #565 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #565 (line in Coconut source)
else:  #565 (line in Coconut source)
    @_coconut_tco  #565 (line in Coconut source)
    @_coconut_match_params('0 m, func')  #572 (line in Coconut source)
    def bind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #565 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #565 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #565 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #565 (line in Coconut source)

        if TYPE_CHECKING:  #565 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #565 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #565 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #565 (line in Coconut source)
        if not _coconut_match_check_7:  #577 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #577 (line in Coconut source)
            if TYPE_CHECKING:  #577 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #577 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #577 (line in Coconut source)
                m = _coconut_sentinel  #577 (line in Coconut source)
                func = _coconut_sentinel  #577 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #577 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #577 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #577 (line in Coconut source)
                if (_is_polymorphic_monad)(_coconut_match_temp_51):  #577 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_51  #577 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_52  #577 (line in Coconut source)
                    if not _coconut_match_kwargs:  #577 (line in Coconut source)
                        _coconut_match_check_7 = True  #577 (line in Coconut source)
            if _coconut_match_check_7:  #577 (line in Coconut source)
                m = _coconut_match_set_name_m  #577 (line in Coconut source)
                func = _coconut_match_set_name_func  #577 (line in Coconut source)
# (the other cases resolve func's placeholders, like pure(x), against m)
                return _coconut_tail_call_of(method(m, "__bind__"))(func)  #577 (line in Coconut source)


        if not _coconut_match_check_7:  #579 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #579 (line in Coconut source)
            if TYPE_CHECKING:  #579 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #579 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #579 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #579 (line in Coconut source)
                m = _coconut_sentinel  #579 (line in Coconut source)
                func = _coconut_sentinel  #579 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #579 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #579 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #579 (line in Coconut source)
                if (defines)(_coconut_match_temp_53, "__bind__"):  #579 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_53  #579 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_54  #579 (line in Coconut source)
                    if not _coconut_match_kwargs:  #579 (line in Coconut source)
                        _coconut_match_check_7 = True  #579 (line in Coconut source)
            if _coconut_match_check_7:  #579 (line in Coconut source)
                m = _coconut_match_set_name_m  #579 (line in Coconut source)
                func = _coconut_match_set_name_func  #579 (line in Coconut source)

                return _coconut_tail_call_of(method(m, "__bind__"))(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)))  #579 (line in Coconut source)

        if not _coconut_match_check_7:  #580 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #580 (line in Coconut source)
            if TYPE_CHECKING:  #580 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #580 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #580 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #580 (line in Coconut source)
                m = _coconut_sentinel  #580 (line in Coconut source)
                func = _coconut_sentinel  #580 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #580 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #580 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #580 (line in Coconut source)
                if (defines)(_coconut_match_temp_55, "__join__"):  #580 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_55  #580 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_56  #580 (line in Coconut source)
                    if not _coconut_match_kwargs:  #580 (line in Coconut source)
                        _coconut_match_check_7 = True  #580 (line in Coconut source)
            if _coconut_match_check_7:  #580 (line in Coconut source)
                m = _coconut_match_set_name_m  #580 (line in Coconut source)
                func = _coconut_match_set_name_func  #580 (line in Coconut source)

                return _coconut_tail_call_of(method(fmap(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)), m), "__join__"))()  #580 (line in Coconut source)

        if not _coconut_match_check_7:  #581 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #581 (line in Coconut source)
            if TYPE_CHECKING:  #581 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #581 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #581 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #581 (line in Coconut source)
                m = _coconut_sentinel  #581 (line in Coconut source)
                func = _coconut_sentinel  #581 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #581 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #581 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #581 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_57):  #581 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_57  #581 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_58  #581 (line in Coconut source)
                    if not _coconut_match_kwargs:  #581 (line in Coconut source)
                        _coconut_match_check_7 = True  #581 (line in Coconut source)
            if _coconut_match_check_7:  #581 (line in Coconut source)
                m = _coconut_match_set_name_m  #581 (line in Coconut source)
                func = _coconut_match_set_name_func  #581 (line in Coconut source)

                return _coconut_tail_call_of(m.and_then)(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)))  #581 (line in Coconut source)

        if not _coconut_match_check_7:  #582 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #582 (line in Coconut source)
            if TYPE_CHECKING:  #582 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #582 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #582 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #582 (line in Coconut source)
                m = _coconut_sentinel  #582 (line in Coconut source)
                func = _coconut_sentinel  #582 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #582 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #582 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #582 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_59):  #582 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_59  #582 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_60  #582 (line in Coconut source)
                    if not _coconut_match_kwargs:  #582 (line in Coconut source)
                        _coconut_match_check_7 = True  #582 (line in Coconut source)
            if _coconut_match_check_7:  #582 (line in Coconut source)
                m = _coconut_match_set_name_m  #582 (line in Coconut source)
                func = _coconut_match_set_name_func  #582 (line in Coconut source)

                return lambda r: func(m(r))(r)  #582 (line in Coconut source)

        if not _coconut_match_check_7:  #583 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #583 (line in Coconut source)
            if TYPE_CHECKING:  #583 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #583 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #583 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #583 (line in Coconut source)
                m = _coconut_sentinel  #583 (line in Coconut source)
                func = _coconut_sentinel  #583 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #583 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #583 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #583 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_61, _Iterator):  #583 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_61  #583 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_62  #583 (line in Coconut source)
                    if not _coconut_match_kwargs:  #583 (line in Coconut source)
                        _coconut_match_check_7 = True  #583 (line in Coconut source)
            if _coconut_match_check_7:  #583 (line in Coconut source)
                m = _coconut_match_set_name_m  #583 (line in Coconut source)
                func = _coconut_match_set_name_func  #583 (line in Coconut source)

                return _coconut_tail_call_of(_flat_items)(m, func)  #583 (line in Coconut source)

        if not _coconut_match_check_7:  #584 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #584 (line in Coconut source)
            if TYPE_CHECKING:  #584 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #584 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #584 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #584 (line in Coconut source)
                m = _coconut_sentinel  #584 (line in Coconut source)
                func = _coconut_sentinel  #584 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #584 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #584 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #584 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_63, _Iterable):  #584 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_63  #584 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_64  #584 (line in Coconut source)
                    if not _coconut_match_kwargs:  #584 (line in Coconut source)
                        _coconut_match_check_7 = True  #584 (line in Coconut source)
            if _coconut_match_check_7:  #584 (line in Coconut source)
                m = _coconut_match_set_name_m  #584 (line in Coconut source)
                func = _coconut_match_set_name_func  #584 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(m, _flat_items(m, func))  #584 (line in Coconut source)

        if not _coconut_match_check_7:  #585 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #585 (line in Coconut source)
            if TYPE_CHECKING:  #585 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #585 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #585 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #585 (line in Coconut source)
                m = _coconut_sentinel  #585 (line in Coconut source)
                func = _coconut_sentinel  #585 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #585 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #585 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #585 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_65  #585 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_66  #585 (line in Coconut source)
                if not _coconut_match_kwargs:  #585 (line in Coconut source)
                    _coconut_match_check_7 = True  #585 (line in Coconut source)
            if _coconut_match_check_7:  #585 (line in Coconut source)
                m = _coconut_match_set_name_m  #585 (line in Coconut source)
                func = _coconut_match_set_name_func  #585 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Monad", m)  #585 (line in Coconut source)



        if _coconut_match_check_7 is False:  #565 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bind[A, B, R, F]:', _coconut_match_args)  #565 (line in Coconut source)




@_coconut_tco  #588 (line in Coconut source)
def bindFrom(func: T.Any, m: T.Any) -> T.Any:  #588 (line in Coconut source)
    """
    bindFrom :: Monad m => (a -> m b) -> m a -> m b
    bindFrom = (=<<)
    """  #592 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, func)  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindFrom)  #588 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #596 (line in Coconut source)

@_coconut_tco  #596 (line in Coconut source)
def seqM(m1: T.Any, m2: _coconut_typevar_M_0) -> _coconut_typevar_M_0:  #596 (line in Coconut source)
    """
    seqM :: Monad m => m a -> m b -> m b
    seqM = (>>)
    """  #600 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda _: m2))  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqM)  #596 (line in Coconut source)


@_coconut_tco  #604 (line in Coconut source)
def join(mm: T.Any) -> T.Any:  #604 (line in Coconut source)
    """
    join :: Monad m => m (m a) -> m a
    -- join is overridden by the __join__ method, if there is one,
    --  and is otherwise bind(mm, id)
    """  #609 (line in Coconut source)
    if (defines)(mm, "__join__") and not (defines)(mm, "__bind__"):  #610 (line in Coconut source)
        return _coconut_tail_call_of(method(mm, "__join__"))()  #610 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mm, ident)  #610 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #604 (line in Coconut source)


def kleisli(f: T.Any, g: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #613 (line in Coconut source)
    """
    kleisli :: Monad m => (a -> m b) -> (b -> m c) -> a -> m c
    kleisli = (>=>)
    """  #617 (line in Coconut source)
    return lambda *args, **kwargs: (bind)(f(*args, **kwargs), g)  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisli)  #613 (line in Coconut source)


@_coconut_tco  #621 (line in Coconut source)
def kleisliFrom(g: T.Any, f: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #621 (line in Coconut source)
    """
    kleisliFrom :: Monad m => (b -> m c) -> (a -> m b) -> a -> m c
    kleisliFrom = (<=<)
    """  #625 (line in Coconut source)
    return _coconut_tail_call_of(kleisli)(f, g)  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisliFrom)  #621 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #629 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #629 (line in Coconut source)

@_coconut_tco  #629 (line in Coconut source)
def liftM(func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut_typevar_B_5], m: T.Any) -> T.Any:  #629 (line in Coconut source)
    """
    liftM :: Monad m => (a1 -> r) -> m a1 -> m r
    """  #632 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda x: pure(func(x))))  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM)  #629 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #636 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #636 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #636 (line in Coconut source)

@_coconut_tco  #636 (line in Coconut source)
def liftM2(func: _coconut.typing.Callable[[_coconut_typevar_A_8, _coconut_typevar_B_6], _coconut_typevar_C_2], m1: T.Any, m2: T.Any) -> T.Any:  #636 (line in Coconut source)
    """
    liftM2 :: Monad m => (a1 -> a2 -> r) -> m a1 -> m a2 -> m r
    """  #639 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda x: (bind)(m2, (lambda y: pure(func(x, y))))))  #640 (line in Coconut source)


# Semigroup and Monoid:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM2)  #636 (line in Coconut source)


if TYPE_CHECKING:  #646 (line in Coconut source)
    @_coconut_tco  #646 (line in Coconut source)
    def _mappend(x: T.Any, y: T.Any) -> T.Any:  #646 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #646 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #646 (line in Coconut source)
else:  #646 (line in Coconut source)
    @_coconut_tco  #646 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #647 (line in Coconut source)
    def _mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #646 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #646 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #646 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #646 (line in Coconut source)

        if TYPE_CHECKING:  #646 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #646 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #646 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #646 (line in Coconut source)
        if not _coconut_match_check_8:  #649 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #649 (line in Coconut source)
            if TYPE_CHECKING:  #649 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #649 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #649 (line in Coconut source)
                x = _coconut_sentinel  #649 (line in Coconut source)
                y = _coconut_sentinel  #649 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #649 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #649 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #649 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_67  #649 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_68  #649 (line in Coconut source)
                if not _coconut_match_kwargs:  #649 (line in Coconut source)
                    _coconut_match_check_8 = True  #649 (line in Coconut source)
            if _coconut_match_check_8:  #649 (line in Coconut source)
                x = _coconut_match_set_name_x  #649 (line in Coconut source)
                y = _coconut_match_set_name_y  #649 (line in Coconut source)
                if (defines)(x, "__mappend__"):  #649 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__mappend__"))(y)  #649 (line in Coconut source)
                else:  #649 (line in Coconut source)
                    _coconut_match_check_8 = False  #649 (line in Coconut source)

        if not _coconut_match_check_8:  #650 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #650 (line in Coconut source)
            if TYPE_CHECKING:  #650 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #650 (line in Coconut source)
            if _coconut_match_args_len == 2:  #650 (line in Coconut source)
                if _coconut_match_args[0] is None:  #650 (line in Coconut source)
                    if not _coconut_match_kwargs:  #650 (line in Coconut source)
                        _coconut_match_check_8 = True  #650 (line in Coconut source)
            if _coconut_match_check_8:  #650 (line in Coconut source)

                return None  #650 (line in Coconut source)

        if not _coconut_match_check_8:  #651 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #651 (line in Coconut source)
            if TYPE_CHECKING:  #651 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #651 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #651 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #651 (line in Coconut source)
                x = _coconut_sentinel  #651 (line in Coconut source)
                y = _coconut_sentinel  #651 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #651 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #651 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #651 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_69):  #651 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_69  #651 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_70  #651 (line in Coconut source)
                    if not _coconut_match_kwargs:  #651 (line in Coconut source)
                        _coconut_match_check_8 = True  #651 (line in Coconut source)
            if _coconut_match_check_8:  #651 (line in Coconut source)
                x = _coconut_match_set_name_x  #651 (line in Coconut source)
                y = _coconut_match_set_name_y  #651 (line in Coconut source)
                if len(x) == len(y):  #651 (line in Coconut source)

                    return tuple((mappend(a, b) for a, b in zip(x, y)))  #651 (line in Coconut source)
                else:  #651 (line in Coconut source)
                    _coconut_match_check_8 = False  #651 (line in Coconut source)

        if not _coconut_match_check_8:  #652 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #652 (line in Coconut source)
            if TYPE_CHECKING:  #652 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #652 (line in Coconut source)
            if _coconut_match_args_len == 2:  #652 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_args[0]):  #652 (line in Coconut source)
                    if not _coconut_match_kwargs:  #652 (line in Coconut source)
                        _coconut_match_check_8 = True  #652 (line in Coconut source)
            if _coconut_match_check_8:  #652 (line in Coconut source)

                raise TypeError("mappend: tuples must have the same length")  #653 (line in Coconut source)

        if not _coconut_match_check_8:  #654 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #654 (line in Coconut source)
            if TYPE_CHECKING:  #654 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #654 (line in Coconut source)
            if _coconut_match_args_len == 2:  #654 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (bool, int, float, complex)):  #654 (line in Coconut source)
                    if not _coconut_match_kwargs:  #654 (line in Coconut source)
                        _coconut_match_check_8 = True  #654 (line in Coconut source)
            if _coconut_match_check_8:  #654 (line in Coconut source)

                raise TypeError("numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #655 (line in Coconut source)

        if not _coconut_match_check_8:  #658 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #658 (line in Coconut source)
            if TYPE_CHECKING:  #658 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #658 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #658 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #658 (line in Coconut source)
                x = _coconut_sentinel  #658 (line in Coconut source)
                y = _coconut_sentinel  #658 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #658 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #658 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #658 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_71, (str, bytes, list)):  #658 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_71  #658 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_72  #658 (line in Coconut source)
                    if not _coconut_match_kwargs:  #658 (line in Coconut source)
                        _coconut_match_check_8 = True  #658 (line in Coconut source)
            if _coconut_match_check_8:  #658 (line in Coconut source)
                x = _coconut_match_set_name_x  #658 (line in Coconut source)
                y = _coconut_match_set_name_y  #658 (line in Coconut source)

                return x + y  #658 (line in Coconut source)

        if not _coconut_match_check_8:  #659 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #659 (line in Coconut source)
            if TYPE_CHECKING:  #659 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #659 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #659 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #659 (line in Coconut source)
                x = _coconut_sentinel  #659 (line in Coconut source)
                y = _coconut_sentinel  #659 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #659 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #659 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #659 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_73, (set, frozenset)):  #659 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_73  #659 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_74  #659 (line in Coconut source)
                    if not _coconut_match_kwargs:  #659 (line in Coconut source)
                        _coconut_match_check_8 = True  #659 (line in Coconut source)
            if _coconut_match_check_8:  #659 (line in Coconut source)
                x = _coconut_match_set_name_x  #659 (line in Coconut source)
                y = _coconut_match_set_name_y  #659 (line in Coconut source)

                return x | y  #659 (line in Coconut source)

        if not _coconut_match_check_8:  #660 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #660 (line in Coconut source)
            if TYPE_CHECKING:  #660 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #660 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #660 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #660 (line in Coconut source)
                x = _coconut_sentinel  #660 (line in Coconut source)
                y = _coconut_sentinel  #660 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #660 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #660 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #660 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_75, _Mapping):  #660 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_75  #660 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_76  #660 (line in Coconut source)
                    if not _coconut_match_kwargs:  #660 (line in Coconut source)
                        _coconut_match_check_8 = True  #660 (line in Coconut source)
            if _coconut_match_check_8:  #660 (line in Coconut source)
                x = _coconut_match_set_name_x  #660 (line in Coconut source)
                y = _coconut_match_set_name_y  #660 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, (flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: y.items(), lambda: x.items()))))  #660 (line in Coconut source)

        if not _coconut_match_check_8:  #661 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #661 (line in Coconut source)
            if TYPE_CHECKING:  #661 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #661 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #661 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #661 (line in Coconut source)
                f = _coconut_sentinel  #661 (line in Coconut source)
                g = _coconut_sentinel  #661 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #661 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #661 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #661 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_77):  #661 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_77  #661 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_78  #661 (line in Coconut source)
                    if not _coconut_match_kwargs:  #661 (line in Coconut source)
                        _coconut_match_check_8 = True  #661 (line in Coconut source)
            if _coconut_match_check_8:  #661 (line in Coconut source)
                f = _coconut_match_set_name_f  #661 (line in Coconut source)
                g = _coconut_match_set_name_g  #661 (line in Coconut source)

                return lambda *args, **kwargs: mappend(f(*args, **kwargs), g(*args, **kwargs))  #661 (line in Coconut source)

        if not _coconut_match_check_8:  #662 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #662 (line in Coconut source)
            if TYPE_CHECKING:  #662 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #662 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #662 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #662 (line in Coconut source)
                x = _coconut_sentinel  #662 (line in Coconut source)
                y = _coconut_sentinel  #662 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #662 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #662 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #662 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_79, _Iterator):  #662 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_79  #662 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_80  #662 (line in Coconut source)
                    if not _coconut_match_kwargs:  #662 (line in Coconut source)
                        _coconut_match_check_8 = True  #662 (line in Coconut source)
            if _coconut_match_check_8:  #662 (line in Coconut source)
                x = _coconut_match_set_name_x  #662 (line in Coconut source)
                y = _coconut_match_set_name_y  #662 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #662 (line in Coconut source)

        if not _coconut_match_check_8:  #663 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #663 (line in Coconut source)
            if TYPE_CHECKING:  #663 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #663 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #663 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #663 (line in Coconut source)
                x = _coconut_sentinel  #663 (line in Coconut source)
                y = _coconut_sentinel  #663 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #663 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #663 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #663 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_81, _Iterable):  #663 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_81  #663 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_82  #663 (line in Coconut source)
                    if not _coconut_match_kwargs:  #663 (line in Coconut source)
                        _coconut_match_check_8 = True  #663 (line in Coconut source)
            if _coconut_match_check_8:  #663 (line in Coconut source)
                x = _coconut_match_set_name_x  #663 (line in Coconut source)
                y = _coconut_match_set_name_y  #663 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #663 (line in Coconut source)

        if not _coconut_match_check_8:  #664 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #664 (line in Coconut source)
            if TYPE_CHECKING:  #664 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #664 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #664 (line in Coconut source)
                x = _coconut_sentinel  #664 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #664 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #664 (line in Coconut source)
                if not _coconut_match_kwargs:  #664 (line in Coconut source)
                    _coconut_match_check_8 = True  #664 (line in Coconut source)
            if _coconut_match_check_8:  #664 (line in Coconut source)
                x = _coconut_match_set_name_x  #664 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Semigroup", x)  #664 (line in Coconut source)



        if _coconut_match_check_8 is False:  #646 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mappend:', _coconut_match_args)  #646 (line in Coconut source)




if TYPE_CHECKING:  #667 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #667 (line in Coconut source)
    def mappend(x: _coconut_typevar_A_9, y: _coconut_typevar_A_9) -> _coconut_typevar_A_9:  #667 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #667 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #667 (line in Coconut source)
else:  #667 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #667 (line in Coconut source)
    def mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #667 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #667 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #667 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #667 (line in Coconut source)

        if TYPE_CHECKING:  #667 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #667 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #667 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #667 (line in Coconut source)
        if not _coconut_match_check_9:  #677 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #677 (line in Coconut source)
            if TYPE_CHECKING:  #677 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #677 (line in Coconut source)
                y = _coconut_sentinel  #677 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #677 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0]  #677 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #677 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_83, Mempty):  #677 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_data_fields(_coconut_match_temp_83, Mempty, 'Mempty', 0)  #677 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_84  #677 (line in Coconut source)
                    if _coconut_match_temp_85 is not None:  #677 (line in Coconut source)
                        if not _coconut_match_kwargs:  #677 (line in Coconut source)
                            _coconut_match_check_9 = True  #677 (line in Coconut source)
            if _coconut_match_check_9:  #677 (line in Coconut source)
                y = _coconut_match_set_name_y  #677 (line in Coconut source)

                return y  #677 (line in Coconut source)

        if not _coconut_match_check_9:  #678 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #678 (line in Coconut source)
            if TYPE_CHECKING:  #678 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #678 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #678 (line in Coconut source)
                x = _coconut_sentinel  #678 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #678 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #678 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1]  #678 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_86, Mempty):  #678 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_data_fields(_coconut_match_temp_86, Mempty, 'Mempty', 0)  #678 (line in Coconut source)
                    if _coconut_match_temp_87 is not None:  #678 (line in Coconut source)
                        if not _coconut_match_kwargs:  #678 (line in Coconut source)
                            _coconut_match_check_9 = True  #678 (line in Coconut source)
            if _coconut_match_check_9:  #678 (line in Coconut source)
                x = _coconut_match_set_name_x  #678 (line in Coconut source)

                return x  #678 (line in Coconut source)

        if not _coconut_match_check_9:  #679 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #679 (line in Coconut source)
            if TYPE_CHECKING:  #679 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #679 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #679 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #679 (line in Coconut source)
                x = _coconut_sentinel  #679 (line in Coconut source)
                y = _coconut_sentinel  #679 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #679 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #679 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #679 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_88  #679 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_89  #679 (line in Coconut source)
                if not _coconut_match_kwargs:  #679 (line in Coconut source)
                    _coconut_match_check_9 = True  #679 (line in Coconut source)
            if _coconut_match_check_9:  #679 (line in Coconut source)
                x = _coconut_match_set_name_x  #679 (line in Coconut source)
                y = _coconut_match_set_name_y  #679 (line in Coconut source)

                return (lambda rx: _mappend(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #679 (line in Coconut source)



        if _coconut_match_check_9 is False:  #667 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mappend[A]:', _coconut_match_args)  #667 (line in Coconut source)




_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #682 (line in Coconut source)

@_coconut_tco  #682 (line in Coconut source)
def mconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut_typevar_A_10:  #682 (line in Coconut source)
    """
    mconcat :: Monoid a => [a] -> a
    """  #685 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: lambda acc, x: mappend(x, acc), 2: mempty}, 3, ())))(reversed(tuple(xs)))  #686 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #682 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #689 (line in Coconut source)

def sconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #689 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #692 (line in Coconut source)
    return reduce(mappend, xs)  #693 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #689 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #696 (line in Coconut source)

@_coconut_tco  #696 (line in Coconut source)
def stimes(n: int, x: _coconut_typevar_A_12) -> _coconut_typevar_A_12:  #696 (line in Coconut source)
    """
    stimes :: (Integral b, Semigroup a) => b -> a -> a
    """  #699 (line in Coconut source)
    if n <= 0:  #700 (line in Coconut source)
        raise ValueError("stimes: positive multiplier expected")  #701 (line in Coconut source)
    return _coconut_tail_call_of((sconcat))((x,) * n)  #702 (line in Coconut source)


# Alternative and MonadPlus:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimes)  #696 (line in Coconut source)


if TYPE_CHECKING:  #708 (line in Coconut source)
    @_coconut_tco  #708 (line in Coconut source)
    def _alt(x: T.Any, y: T.Any) -> T.Any:  #708 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #708 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #708 (line in Coconut source)
else:  #708 (line in Coconut source)
    @_coconut_tco  #708 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #709 (line in Coconut source)
    def _alt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #708 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #708 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #708 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #708 (line in Coconut source)

        if TYPE_CHECKING:  #708 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #708 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #708 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #708 (line in Coconut source)
        if not _coconut_match_check_10:  #711 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #711 (line in Coconut source)
            if TYPE_CHECKING:  #711 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #711 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #711 (line in Coconut source)
                x = _coconut_sentinel  #711 (line in Coconut source)
                y = _coconut_sentinel  #711 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #711 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #711 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #711 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_90  #711 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_91  #711 (line in Coconut source)
                if not _coconut_match_kwargs:  #711 (line in Coconut source)
                    _coconut_match_check_10 = True  #711 (line in Coconut source)
            if _coconut_match_check_10:  #711 (line in Coconut source)
                x = _coconut_match_set_name_x  #711 (line in Coconut source)
                y = _coconut_match_set_name_y  #711 (line in Coconut source)
                if (defines)(x, "__alt__"):  #711 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__alt__"))(y)  #711 (line in Coconut source)
                else:  #711 (line in Coconut source)
                    _coconut_match_check_10 = False  #711 (line in Coconut source)

        if not _coconut_match_check_10:  #712 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #712 (line in Coconut source)
            if TYPE_CHECKING:  #712 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #712 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #712 (line in Coconut source)
                y = _coconut_sentinel  #712 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #712 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (Fail, Empty)):  #712 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #712 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_92  #712 (line in Coconut source)
                    if not _coconut_match_kwargs:  #712 (line in Coconut source)
                        _coconut_match_check_10 = True  #712 (line in Coconut source)
            if _coconut_match_check_10:  #712 (line in Coconut source)
                y = _coconut_match_set_name_y  #712 (line in Coconut source)

                return y  #712 (line in Coconut source)

        if not _coconut_match_check_10:  #713 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #713 (line in Coconut source)
            if TYPE_CHECKING:  #713 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #713 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #713 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #713 (line in Coconut source)
                x = _coconut_sentinel  #713 (line in Coconut source)
                y = _coconut_sentinel  #713 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #713 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #713 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #713 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_93, Polymorphic):  #713 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_93  #713 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_94  #713 (line in Coconut source)
                    if not _coconut_match_kwargs:  #713 (line in Coconut source)
                        _coconut_match_check_10 = True  #713 (line in Coconut source)
            if _coconut_match_check_10:  #713 (line in Coconut source)
                x = _coconut_match_set_name_x  #713 (line in Coconut source)
                y = _coconut_match_set_name_y  #713 (line in Coconut source)

                return ByType("<|>", lambda example: alt((asTypeOf)(x, example), (asTypeOf)(y, example)))  #713 (line in Coconut source)

        if not _coconut_match_check_10:  #714 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #714 (line in Coconut source)
            if TYPE_CHECKING:  #714 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #714 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #714 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #714 (line in Coconut source)
                x = _coconut_sentinel  #714 (line in Coconut source)
                y = _coconut_sentinel  #714 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #714 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #714 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #714 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_95, (str, bytes, list, tuple)):  #714 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_95  #714 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_96  #714 (line in Coconut source)
                    if not _coconut_match_kwargs:  #714 (line in Coconut source)
                        _coconut_match_check_10 = True  #714 (line in Coconut source)
            if _coconut_match_check_10:  #714 (line in Coconut source)
                x = _coconut_match_set_name_x  #714 (line in Coconut source)
                y = _coconut_match_set_name_y  #714 (line in Coconut source)

                return x + y  #714 (line in Coconut source)

        if not _coconut_match_check_10:  #715 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #715 (line in Coconut source)
            if TYPE_CHECKING:  #715 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #715 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #715 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #715 (line in Coconut source)
                x = _coconut_sentinel  #715 (line in Coconut source)
                y = _coconut_sentinel  #715 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #715 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #715 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #715 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_97, _Iterator):  #715 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_97  #715 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_98  #715 (line in Coconut source)
                    if not _coconut_match_kwargs:  #715 (line in Coconut source)
                        _coconut_match_check_10 = True  #715 (line in Coconut source)
            if _coconut_match_check_10:  #715 (line in Coconut source)
                x = _coconut_match_set_name_x  #715 (line in Coconut source)
                y = _coconut_match_set_name_y  #715 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #715 (line in Coconut source)

        if not _coconut_match_check_10:  #716 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #716 (line in Coconut source)
            if TYPE_CHECKING:  #716 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #716 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #716 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #716 (line in Coconut source)
                x = _coconut_sentinel  #716 (line in Coconut source)
                y = _coconut_sentinel  #716 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #716 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #716 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #716 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_99, _Iterable):  #716 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_99  #716 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_100  #716 (line in Coconut source)
                    if not _coconut_match_kwargs:  #716 (line in Coconut source)
                        _coconut_match_check_10 = True  #716 (line in Coconut source)
            if _coconut_match_check_10:  #716 (line in Coconut source)
                x = _coconut_match_set_name_x  #716 (line in Coconut source)
                y = _coconut_match_set_name_y  #716 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #716 (line in Coconut source)

        if not _coconut_match_check_10:  #717 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #717 (line in Coconut source)
            if TYPE_CHECKING:  #717 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #717 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #717 (line in Coconut source)
                x = _coconut_sentinel  #717 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #717 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #717 (line in Coconut source)
                if not _coconut_match_kwargs:  #717 (line in Coconut source)
                    _coconut_match_check_10 = True  #717 (line in Coconut source)
            if _coconut_match_check_10:  #717 (line in Coconut source)
                x = _coconut_match_set_name_x  #717 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Alternative", x)  #717 (line in Coconut source)



        if _coconut_match_check_10 is False:  #708 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alt:', _coconut_match_args)  #708 (line in Coconut source)




if TYPE_CHECKING:  #720 (line in Coconut source)
    def alt(x: T.Any, y: T.Any) -> T.Any:  #720 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #720 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #720 (line in Coconut source)
else:  #720 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #720 (line in Coconut source)
    def alt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #720 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #720 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #720 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #720 (line in Coconut source)

        if TYPE_CHECKING:  #720 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #720 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #720 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #720 (line in Coconut source)
        if not _coconut_match_check_11:  #728 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #728 (line in Coconut source)
            if TYPE_CHECKING:  #728 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #728 (line in Coconut source)
                y = _coconut_sentinel  #728 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #728 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[0]  #728 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #728 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_101, Empty):  #728 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_data_fields(_coconut_match_temp_101, Empty, 'Empty', 0)  #728 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_102  #728 (line in Coconut source)
                    if _coconut_match_temp_103 is not None:  #728 (line in Coconut source)
                        if not _coconut_match_kwargs:  #728 (line in Coconut source)
                            _coconut_match_check_11 = True  #728 (line in Coconut source)
            if _coconut_match_check_11:  #728 (line in Coconut source)
                y = _coconut_match_set_name_y  #728 (line in Coconut source)

                return y  #728 (line in Coconut source)

        if not _coconut_match_check_11:  #729 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #729 (line in Coconut source)
            if TYPE_CHECKING:  #729 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #729 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #729 (line in Coconut source)
                x = _coconut_sentinel  #729 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #729 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #729 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1]  #729 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_104, Empty):  #729 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_data_fields(_coconut_match_temp_104, Empty, 'Empty', 0)  #729 (line in Coconut source)
                    if _coconut_match_temp_105 is not None:  #729 (line in Coconut source)
                        if not _coconut_match_kwargs:  #729 (line in Coconut source)
                            _coconut_match_check_11 = True  #729 (line in Coconut source)
            if _coconut_match_check_11:  #729 (line in Coconut source)
                x = _coconut_match_set_name_x  #729 (line in Coconut source)

                return x  #729 (line in Coconut source)

        if not _coconut_match_check_11:  #730 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #730 (line in Coconut source)
            if TYPE_CHECKING:  #730 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #730 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #730 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #730 (line in Coconut source)
                x = _coconut_sentinel  #730 (line in Coconut source)
                y = _coconut_sentinel  #730 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #730 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #730 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #730 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_106  #730 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_107  #730 (line in Coconut source)
                if not _coconut_match_kwargs:  #730 (line in Coconut source)
                    _coconut_match_check_11 = True  #730 (line in Coconut source)
            if _coconut_match_check_11:  #730 (line in Coconut source)
                x = _coconut_match_set_name_x  #730 (line in Coconut source)
                y = _coconut_match_set_name_y  #730 (line in Coconut source)

                return (lambda rx: _alt(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #730 (line in Coconut source)



        if _coconut_match_check_11 is False:  #720 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def alt:', _coconut_match_args)  #720 (line in Coconut source)




mplus = alt  #733 (line in Coconut source)

#: mzero :: MonadPlus m => m a
mzero: T.Any = empty  #736 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #736 (line in Coconut source)


@_coconut_tco  #739 (line in Coconut source)
def guard(cond: bool) -> T.Any:  #739 (line in Coconut source)
    """
    guard :: Alternative f => Bool -> f ()
    """  #742 (line in Coconut source)
    if cond:  #743 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #743 (line in Coconut source)
    return empty  #743 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guard)  #739 (line in Coconut source)


@_coconut_tco  #746 (line in Coconut source)
def optional(xs: T.Any) -> T.Any:  #746 (line in Coconut source)
    """
    import Control.Applicative
    optional :: Alternative f => f a -> f (Maybe a)
    """  #750 (line in Coconut source)
    from prelude.base.types import Just  #751 (line in Coconut source)
    from prelude.base.types import nothing  #751 (line in Coconut source)
    return _coconut_tail_call_of((alt))(fmap(Just, xs), pure(nothing))  #752 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #746 (line in Coconut source)


__all__ = ["bot", "Monadic", "Polymorphic", "Pure", "Fail", "Mempty", "Empty", "Deferred", "Lift", "LiftIO", "lift", "liftIO", "rebuild", "pure_as", "fail_as", "mempty_as", "empty_as", "mempty", "empty", "pure", "return_", "fail", "asTypeOf", "SupportsFmap", "fmap", "fmapConst", "fmapFlipped", "fmapConstFlipped", "void", "ap", "liftA", "liftA2", "liftA3", "seqAr", "seqAl", "apFlipped", "SupportsBind", "bind", "bindFrom", "seqM", "join", "kleisli", "kleisliFrom", "liftM", "liftM2", "mappend", "mconcat", "sconcat", "stimes", "alt", "mplus", "mzero", "guard", "optional"]  #755 (line in Coconut source)
