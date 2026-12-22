#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x68073c4d

# Compiled with Coconut version 3.4.0-post_dev17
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
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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
from collections.abc import MappingView as _MappingView  #35 (line in Coconut source)

from prelude.base.instances import declares  #42 (line in Coconut source)
from prelude.base.instances import defines  #42 (line in Coconut source)
from prelude.base.instances import method  #42 (line in Coconut source)
from prelude.base.instances import noInstance  #42 (line in Coconut source)


# Coconut's built-in fmap, before we shadow it
_builtin_fmap: T.Any = fmap  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)


# Bottom:
bot: T.Any = T.cast(T.Any, ...)  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)


# Do notation:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #56 (line in Coconut source)
class Monadic(_coconut.typing.Generic[_coconut_typevar_A_0]):  #56 (line in Coconut source)
    """
    Base class of the monads (whose results are As), which lets them be
    awaited in an @do async def block: x = await m is Haskell's x <- m
    (see do).
    """  #61 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)

    def __await__(self) -> T.Generator[T.Any, T.Any, _coconut_typevar_A_0]:  #64 (line in Coconut source)
        return (yield self)  #65 (line in Coconut source)


# Placeholders for return-type polymorphism:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #65 (line in Coconut source)

class Polymorphic(Monadic[T.Any]):  #71 (line in Coconut source)
    """
    Base class of the placeholder values pure(x), fail(msg), mempty, and
    empty, whose concrete type is decided by the values they are combined with.
    """  #75 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)

    def resolve_as(self, example: T.Any) -> T.Any:  #78 (line in Coconut source)
        """Convert this placeholder into a value of the same type as example."""  #79 (line in Coconut source)
        raise NotImplementedError  #80 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #80 (line in Coconut source)

class Generalizable():  #83 (line in Coconut source)
    """
    Base class of State, Reader, and Writer, whose actions can be used in a
    monad transformer too, as in Haskell, where modify(f) has type m ().
    """  #87 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)

    def generalize(self) -> T.Any:  #90 (line in Coconut source)
        """The same action in any monad that supports it, as a placeholder."""  #91 (line in Coconut source)
        raise NotImplementedError  #92 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #94 (line in Coconut source)
        raise NotImplementedError  #95 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #95 (line in Coconut source)

def _type_of(example: T.Any) -> type:  #98 (line in Coconut source)
    return example if (isinstance)(example, type) else type(example)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_of)  #98 (line in Coconut source)


def _is_plain_tuple(example: T.Any) -> bool:  #102 (line in Coconut source)
    return _type_of(example) is tuple  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_plain_tuple)  #102 (line in Coconut source)


def _is_function(obj: T.Any) -> bool:  #106 (line in Coconut source)
    """Whether obj should get the function (reader) instances."""  #107 (line in Coconut source)
    return callable(obj) and not (isinstance)(obj, (_Iterable, Polymorphic))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_function)  #106 (line in Coconut source)


def _is_subtype(example: T.Any, classes: _coconut.typing.Union[type, T.Tuple[type, ...]]) -> bool:  #111 (line in Coconut source)
    return (issubclass)(_type_of(example), classes)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subtype)  #111 (line in Coconut source)


if TYPE_CHECKING:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def rebuild(example: T.Any, items: _coconut.typing.Iterable[T.Any]) -> T.Any:  #115 (line in Coconut source)
        """Build a container like example (an instance or a type) holding items."""  #115 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    @_coconut_match_params('0 example, items', {"example": 'T.Any', "items": '_coconut.typing.Iterable[T.Any]', "return": 'T.Any'})  #116 (line in Coconut source)
    def rebuild(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)
        """Build a container like example (an instance or a type) holding items."""  #115 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

        if TYPE_CHECKING:  #115 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #115 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #115 (line in Coconut source)
        if not _coconut_match_check_0:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #119 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #119 (line in Coconut source)
                example = _coconut_sentinel  #119 (line in Coconut source)
                items = _coconut_sentinel  #119 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #119 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #119 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_0  #119 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_1  #119 (line in Coconut source)
                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                    _coconut_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                example = _coconut_match_set_name_example  #119 (line in Coconut source)
                items = _coconut_match_set_name_items  #119 (line in Coconut source)
                if _is_subtype(example, str):  #119 (line in Coconut source)

                    chars = tuple(items)  #120 (line in Coconut source)
                    return "".join(chars) if all(((isinstance)(c, str) and len(c) == 1 for c in chars)) else list(chars)  #121 (line in Coconut source)
                else:  #119 (line in Coconut source)
                    _coconut_match_check_0 = False  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #122 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #122 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #122 (line in Coconut source)
                example = _coconut_sentinel  #122 (line in Coconut source)
                items = _coconut_sentinel  #122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #122 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #122 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_2  #122 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_3  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_0 = True  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)
                example = _coconut_match_set_name_example  #122 (line in Coconut source)
                items = _coconut_match_set_name_items  #122 (line in Coconut source)
                if _is_subtype(example, (bytes, bytearray)):  #122 (line in Coconut source)

                    byte_values = tuple(items)  #123 (line in Coconut source)
                    if not all(((isinstance)(b, int) and 0 <= b < 256 for b in byte_values)):  #125 (line in Coconut source)
                        return list(byte_values)  #125 (line in Coconut source)
                    if _is_subtype(example, bytearray):  #126 (line in Coconut source)
                        return _coconut_tail_call_of(bytearray)(byte_values)  #126 (line in Coconut source)
                    return bytes(byte_values)  #127 (line in Coconut source)
                else:  #122 (line in Coconut source)
                    _coconut_match_check_0 = False  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #129 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #129 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #129 (line in Coconut source)
                example = _coconut_sentinel  #129 (line in Coconut source)
                items = _coconut_sentinel  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #129 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #129 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  #129 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_5  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)
                example = _coconut_match_set_name_example  #129 (line in Coconut source)
                items = _coconut_match_set_name_items  #129 (line in Coconut source)
                if _is_subtype(example, (range, _MappingView)):  #129 (line in Coconut source)

                    return list(items)  #129 (line in Coconut source)
                else:  #129 (line in Coconut source)
                    _coconut_match_check_0 = False  #129 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #130 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #130 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #130 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  # type: ignore  #130 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  # type: ignore  #130 (line in Coconut source)
                example = _coconut_sentinel  # type: ignore  #130 (line in Coconut source)
                items = _coconut_sentinel  # type: ignore  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  # type: ignore  #130 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  # type: ignore  #130 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  # type: ignore  #130 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_6  # type: ignore  #130 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_7  # type: ignore  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #130 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #130 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #130 (line in Coconut source)
                example = _coconut_match_set_name_example  # type: ignore  #130 (line in Coconut source)
                items = _coconut_match_set_name_items  # type: ignore  #130 (line in Coconut source)
                if _is_subtype(example, _Mapping):  # type: ignore  #130 (line in Coconut source)

                    return _coconut_tail_call_of(_type_of(example))(items)  # type: ignore  #130 (line in Coconut source)
                else:  # type: ignore  #130 (line in Coconut source)
                    _coconut_match_check_0 = False  # type: ignore  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #131 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #131 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #131 (line in Coconut source)
                example = _coconut_sentinel  #131 (line in Coconut source)
                items = _coconut_sentinel  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #131 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #131 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_8  #131 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_9  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                example = _coconut_match_set_name_example  #131 (line in Coconut source)
                items = _coconut_match_set_name_items  #131 (line in Coconut source)
                if _is_subtype(example, _Iterator) or not _is_subtype(example, _Iterable):  #131 (line in Coconut source)

                    return iter(tuple(items))  #131 (line in Coconut source)
                else:  #131 (line in Coconut source)
                    _coconut_match_check_0 = False  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #132 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #132 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #132 (line in Coconut source)
                example = _coconut_sentinel  #132 (line in Coconut source)
                items = _coconut_sentinel  #132 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #132 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #132 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_10  #132 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_11  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)
                example = _coconut_match_set_name_example  #132 (line in Coconut source)
                items = _coconut_match_set_name_items  #132 (line in Coconut source)

                return makedata(_type_of(example), *items, fallback_to_init=True)  #132 (line in Coconut source)



        if _coconut_match_check_0 is False:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rebuild:', _coconut_match_args)  #115 (line in Coconut source)




@_coconut_tco  #135 (line in Coconut source)
def is_expected(x: T.Any) -> bool:  #135 (line in Coconut source)
    """
    Whether x is a Coconut Expected. Each separately compiled Coconut package
    has its own Expected class, so this recognizes any of them by interface.
    """  #139 (line in Coconut source)
    if TYPE_CHECKING:  #140 (line in Coconut source)
        return (isinstance)(x, Expected) or (  #140 (line in Coconut source)
            type(x).__name__ == "Expected"  #141 (line in Coconut source)
            and (hasattr)(x, "and_then") and  #142 (line in Coconut source)
            (hasattr)(x, "result_or_else"))  #143 (line in Coconut source)
    else:  #140 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(x, Expected)  #140 (line in Coconut source)
        if _coconut_tail_operand_0:  #141 (line in Coconut source)
            return _coconut_tail_operand_0  #141 (line in Coconut source)
        _coconut_tail_operand_0 = type(x).__name__ == "Expected"  #141 (line in Coconut source)
        if not _coconut_tail_operand_0:  #142 (line in Coconut source)
            return _coconut_tail_operand_0  #142 (line in Coconut source)
        _coconut_tail_operand_0 = (hasattr)(x, "and_then")  #142 (line in Coconut source)
        if not _coconut_tail_operand_0:  #143 (line in Coconut source)
            return _coconut_tail_operand_0  #143 (line in Coconut source)
        return _coconut_tail_call_of((hasattr))(x, "result_or_else")  #143 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_expected)  #135 (line in Coconut source)


def _function_value(example: T.Any) -> bool:  #147 (line in Coconut source)
    """Whether example is a function (rather than a type), for the function instances."""  #148 (line in Coconut source)
    return _is_function(example) and not (isinstance)(example, type)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_value)  #147 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _iterable_like(example: T.Any) -> bool:  #152 (line in Coconut source)
    """Whether example is an iterable or an iterable type, for the list instances."""  #153 (line in Coconut source)
    if TYPE_CHECKING:  #154 (line in Coconut source)
        return (isinstance)(example, _Iterable) or _is_subtype(example, _Iterable)  #154 (line in Coconut source)
    else:  #154 (line in Coconut source)
        _coconut_tail_operand_1 = (isinstance)(example, _Iterable)  #154 (line in Coconut source)
        if _coconut_tail_operand_1:  #154 (line in Coconut source)
            return _coconut_tail_operand_1  #154 (line in Coconut source)
        return _coconut_tail_call_of(_is_subtype)(example, _Iterable)  #154 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iterable_like)  #152 (line in Coconut source)


if TYPE_CHECKING:  #157 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    def pure_as(x: T.Any, example: T.Any) -> T.Any:  #157 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #157 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #157 (line in Coconut source)
else:  #157 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    @_coconut_match_params('0 x, example', {"x": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #158 (line in Coconut source)
    def pure_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #157 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #157 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

        if TYPE_CHECKING:  #157 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #157 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #157 (line in Coconut source)
        if not _coconut_match_check_1:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #160 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #160 (line in Coconut source)
                x = _coconut_sentinel  #160 (line in Coconut source)
                example = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #160 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #160 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #160 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_13  #160 (line in Coconut source)
                if not _coconut_match_kwargs:  #160 (line in Coconut source)
                    _coconut_match_check_1 = True  #160 (line in Coconut source)
            if _coconut_match_check_1:  #160 (line in Coconut source)
                x = _coconut_match_set_name_x  #160 (line in Coconut source)
                example = _coconut_match_set_name_example  #160 (line in Coconut source)
                if (defines)(example, "__pure__"):  #160 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__pure__"))(x)  #160 (line in Coconut source)
                else:  #160 (line in Coconut source)
                    _coconut_match_check_1 = False  #160 (line in Coconut source)

        if not _coconut_match_check_1:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #161 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #161 (line in Coconut source)
                x = _coconut_sentinel  #161 (line in Coconut source)
                example = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #161 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #161 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_15):  #161 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #161 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_15  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)
                x = _coconut_match_set_name_x  #161 (line in Coconut source)
                example = _coconut_match_set_name_example  #161 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(x)  #161 (line in Coconut source)

        if not _coconut_match_check_1:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #162 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #162 (line in Coconut source)
                x = _coconut_sentinel  #162 (line in Coconut source)
                example = _coconut_sentinel  #162 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #162 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #162 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #162 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_17  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_1 = True  #162 (line in Coconut source)
            if _coconut_match_check_1:  #162 (line in Coconut source)
                x = _coconut_match_set_name_x  #162 (line in Coconut source)
                example = _coconut_match_set_name_example  #162 (line in Coconut source)
                if example is Expected:  #162 (line in Coconut source)

                    return _coconut_tail_call_of(Expected)(x)  #162 (line in Coconut source)
                else:  #162 (line in Coconut source)
                    _coconut_match_check_1 = False  #162 (line in Coconut source)

        if not _coconut_match_check_1:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #163 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #163 (line in Coconut source)
                x = _coconut_sentinel  #163 (line in Coconut source)
                example = _coconut_sentinel  #163 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #163 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #163 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_19):  #163 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #163 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_19  #163 (line in Coconut source)
                    if not _coconut_match_kwargs:  #163 (line in Coconut source)
                        _coconut_match_check_1 = True  #163 (line in Coconut source)
            if _coconut_match_check_1:  #163 (line in Coconut source)
                x = _coconut_match_set_name_x  #163 (line in Coconut source)
                example = _coconut_match_set_name_example  #163 (line in Coconut source)

                return const(x)  #163 (line in Coconut source)

        if not _coconut_match_check_1:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #164 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #164 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #164 (line in Coconut source)
                x = _coconut_sentinel  #164 (line in Coconut source)
                example = _coconut_sentinel  #164 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #164 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #164 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_21):  #164 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #164 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_21  #164 (line in Coconut source)
                    if not _coconut_match_kwargs:  #164 (line in Coconut source)
                        _coconut_match_check_1 = True  #164 (line in Coconut source)
            if _coconut_match_check_1:  #164 (line in Coconut source)
                x = _coconut_match_set_name_x  #164 (line in Coconut source)
                example = _coconut_match_set_name_example  #164 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, (x,))  #164 (line in Coconut source)

        if not _coconut_match_check_1:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #165 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #165 (line in Coconut source)
                example = _coconut_sentinel  #165 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #165 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_22  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                    _coconut_match_check_1 = True  #165 (line in Coconut source)
            if _coconut_match_check_1:  #165 (line in Coconut source)
                example = _coconut_match_set_name_example  #165 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Applicative", example)  #165 (line in Coconut source)



        if _coconut_match_check_1 is False:  #157 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pure_as:', _coconut_match_args)  #157 (line in Coconut source)




if TYPE_CHECKING:  #168 (line in Coconut source)
    @_coconut_tco  #168 (line in Coconut source)
    def fail_as(msg: str, example: T.Any) -> T.Any:  #168 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #168 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #168 (line in Coconut source)
else:  #168 (line in Coconut source)
    @_coconut_tco  #168 (line in Coconut source)
    @_coconut_match_params('0 msg, example', {"msg": 'str', "example": 'T.Any', "return": 'T.Any'})  #169 (line in Coconut source)
    def fail_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #168 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #168 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #168 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #168 (line in Coconut source)

        if TYPE_CHECKING:  #168 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #168 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #168 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #168 (line in Coconut source)
        if not _coconut_match_check_2:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #171 (line in Coconut source)
                msg = _coconut_sentinel  #171 (line in Coconut source)
                example = _coconut_sentinel  #171 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #171 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #171 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_23  #171 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_24  #171 (line in Coconut source)
                if not _coconut_match_kwargs:  #171 (line in Coconut source)
                    _coconut_match_check_2 = True  #171 (line in Coconut source)
            if _coconut_match_check_2:  #171 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #171 (line in Coconut source)
                example = _coconut_match_set_name_example  #171 (line in Coconut source)
                if (defines)(example, "__fail__"):  #171 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__fail__"))(msg)  #171 (line in Coconut source)
                else:  #171 (line in Coconut source)
                    _coconut_match_check_2 = False  #171 (line in Coconut source)

        if not _coconut_match_check_2:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
            if TYPE_CHECKING:  #172 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #172 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #172 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #172 (line in Coconut source)
                msg = _coconut_sentinel  #172 (line in Coconut source)
                example = _coconut_sentinel  #172 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #172 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #172 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_26):  #172 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_25  #172 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_26  #172 (line in Coconut source)
                    if not _coconut_match_kwargs:  #172 (line in Coconut source)
                        _coconut_match_check_2 = True  #172 (line in Coconut source)
            if _coconut_match_check_2:  #172 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #172 (line in Coconut source)
                example = _coconut_match_set_name_example  #172 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(error=ValueError(msg))  #172 (line in Coconut source)

        if not _coconut_match_check_2:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
            if TYPE_CHECKING:  #173 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #173 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #173 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #173 (line in Coconut source)
                msg = _coconut_sentinel  #173 (line in Coconut source)
                example = _coconut_sentinel  #173 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #173 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #173 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_27  #173 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_28  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_2 = True  #173 (line in Coconut source)
            if _coconut_match_check_2:  #173 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #173 (line in Coconut source)
                example = _coconut_match_set_name_example  #173 (line in Coconut source)
                if example is Expected:  #173 (line in Coconut source)

                    return _coconut_tail_call_of(Expected)(error=ValueError(msg))  #173 (line in Coconut source)
                else:  #173 (line in Coconut source)
                    _coconut_match_check_2 = False  #173 (line in Coconut source)

        if not _coconut_match_check_2:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if TYPE_CHECKING:  #174 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #174 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #174 (line in Coconut source)
                example = _coconut_sentinel  #174 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #174 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_29):  #174 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_29  #174 (line in Coconut source)
                    if not _coconut_match_kwargs:  #174 (line in Coconut source)
                        _coconut_match_check_2 = True  #174 (line in Coconut source)
            if _coconut_match_check_2:  #174 (line in Coconut source)
                example = _coconut_match_set_name_example  #174 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #174 (line in Coconut source)

        if not _coconut_match_check_2:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #175 (line in Coconut source)
            if TYPE_CHECKING:  #175 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #175 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #175 (line in Coconut source)
                msg = _coconut_sentinel  #175 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("msg" not in _coconut_match_kwargs):  #175 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[0]  #175 (line in Coconut source)
                if not _coconut_match_kwargs:  #175 (line in Coconut source)
                    _coconut_match_check_2 = True  #175 (line in Coconut source)
            if _coconut_match_check_2:  #175 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #175 (line in Coconut source)

                raise ValueError(msg)  #176 (line in Coconut source)



        if _coconut_match_check_2 is False:  #168 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fail_as:', _coconut_match_args)  #168 (line in Coconut source)




if TYPE_CHECKING:  #179 (line in Coconut source)
    @_coconut_tco  #179 (line in Coconut source)
    def mempty_as(example: T.Any) -> T.Any:  #179 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #179 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #179 (line in Coconut source)
else:  #179 (line in Coconut source)
    @_coconut_tco  #179 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #180 (line in Coconut source)
    def mempty_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #179 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #179 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #179 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #179 (line in Coconut source)

        if TYPE_CHECKING:  #179 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #179 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #179 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #179 (line in Coconut source)
        if not _coconut_match_check_3:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if TYPE_CHECKING:  #182 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #182 (line in Coconut source)
                example = _coconut_sentinel  #182 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #182 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_30  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_3 = True  #182 (line in Coconut source)
            if _coconut_match_check_3:  #182 (line in Coconut source)
                example = _coconut_match_set_name_example  #182 (line in Coconut source)
                if (defines)(example, "__mempty__"):  #182 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__mempty__"))()  #182 (line in Coconut source)
                else:  #182 (line in Coconut source)
                    _coconut_match_check_3 = False  #182 (line in Coconut source)

        if not _coconut_match_check_3:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if TYPE_CHECKING:  #183 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #183 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #183 (line in Coconut source)
                example = _coconut_sentinel  #183 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #183 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_31  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_3 = True  #183 (line in Coconut source)
            if _coconut_match_check_3:  #183 (line in Coconut source)
                example = _coconut_match_set_name_example  #183 (line in Coconut source)
                if example is None or example is type(None):  #183 (line in Coconut source)

                    return None  #183 (line in Coconut source)
                else:  #183 (line in Coconut source)
                    _coconut_match_check_3 = False  #183 (line in Coconut source)

        if not _coconut_match_check_3:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #184 (line in Coconut source)
            if TYPE_CHECKING:  #184 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #184 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #184 (line in Coconut source)
                example = _coconut_sentinel  #184 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #184 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_32  #184 (line in Coconut source)
                if not _coconut_match_kwargs:  #184 (line in Coconut source)
                    _coconut_match_check_3 = True  #184 (line in Coconut source)
            if _coconut_match_check_3:  #184 (line in Coconut source)
                example = _coconut_match_set_name_example  #184 (line in Coconut source)
                if _is_plain_tuple(example) and not (isinstance)(example, type):  #184 (line in Coconut source)

                    return tuple((mempty_as(x) for x in example))  #184 (line in Coconut source)
                else:  #184 (line in Coconut source)
                    _coconut_match_check_3 = False  #184 (line in Coconut source)

        if not _coconut_match_check_3:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
            if TYPE_CHECKING:  #185 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #185 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #185 (line in Coconut source)
                example = _coconut_sentinel  #185 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #185 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_33):  #185 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_33  #185 (line in Coconut source)
                    if not _coconut_match_kwargs:  #185 (line in Coconut source)
                        _coconut_match_check_3 = True  #185 (line in Coconut source)
            if _coconut_match_check_3:  #185 (line in Coconut source)
                example = _coconut_match_set_name_example  #185 (line in Coconut source)

                return const(mempty)  #185 (line in Coconut source)

        if not _coconut_match_check_3:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
            if TYPE_CHECKING:  #186 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #186 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #186 (line in Coconut source)
                example = _coconut_sentinel  #186 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #186 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_34  #186 (line in Coconut source)
                if not _coconut_match_kwargs:  #186 (line in Coconut source)
                    _coconut_match_check_3 = True  #186 (line in Coconut source)
            if _coconut_match_check_3:  #186 (line in Coconut source)
                example = _coconut_match_set_name_example  #186 (line in Coconut source)
                if _is_subtype(example, (bool, int, float, complex)):  #186 (line in Coconut source)

                    raise TypeError(  #187 (line in Coconut source)
                        "numbers have multiple Monoid instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #188 (line in Coconut source)
                else:  #186 (line in Coconut source)
                    _coconut_match_check_3 = False  #186 (line in Coconut source)

        if not _coconut_match_check_3:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
            if TYPE_CHECKING:  #190 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #190 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #190 (line in Coconut source)
                example = _coconut_sentinel  #190 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #190 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_35):  #190 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_35  #190 (line in Coconut source)
                    if not _coconut_match_kwargs:  #190 (line in Coconut source)
                        _coconut_match_check_3 = True  #190 (line in Coconut source)
            if _coconut_match_check_3:  #190 (line in Coconut source)
                example = _coconut_match_set_name_example  #190 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #190 (line in Coconut source)

        if not _coconut_match_check_3:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #191 (line in Coconut source)
            if TYPE_CHECKING:  #191 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #191 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #191 (line in Coconut source)
                example = _coconut_sentinel  #191 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #191 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_36  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_3 = True  #191 (line in Coconut source)
            if _coconut_match_check_3:  #191 (line in Coconut source)
                example = _coconut_match_set_name_example  #191 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Monoid", example)  #191 (line in Coconut source)



        if _coconut_match_check_3 is False:  #179 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mempty_as:', _coconut_match_args)  #179 (line in Coconut source)




if TYPE_CHECKING:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    def empty_as(example: T.Any) -> T.Any:  #194 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #194 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #194 (line in Coconut source)
else:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #195 (line in Coconut source)
    def empty_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #194 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #194 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #194 (line in Coconut source)

        if TYPE_CHECKING:  #194 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #194 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #194 (line in Coconut source)
        if not _coconut_match_check_4:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #197 (line in Coconut source)
            if TYPE_CHECKING:  #197 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #197 (line in Coconut source)
                example = _coconut_sentinel  #197 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #197 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_37  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  #197 (line in Coconut source)
                    _coconut_match_check_4 = True  #197 (line in Coconut source)
            if _coconut_match_check_4:  #197 (line in Coconut source)
                example = _coconut_match_set_name_example  #197 (line in Coconut source)
                if (defines)(example, "__empty__"):  #197 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__empty__"))()  #197 (line in Coconut source)
                else:  #197 (line in Coconut source)
                    _coconut_match_check_4 = False  #197 (line in Coconut source)

        if not _coconut_match_check_4:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #198 (line in Coconut source)
            if TYPE_CHECKING:  #198 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #198 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #198 (line in Coconut source)
                example = _coconut_sentinel  #198 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #198 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_38):  #198 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_38  #198 (line in Coconut source)
                    if not _coconut_match_kwargs:  #198 (line in Coconut source)
                        _coconut_match_check_4 = True  #198 (line in Coconut source)
            if _coconut_match_check_4:  #198 (line in Coconut source)
                example = _coconut_match_set_name_example  #198 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #198 (line in Coconut source)

        if not _coconut_match_check_4:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #199 (line in Coconut source)
            if TYPE_CHECKING:  #199 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #199 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #199 (line in Coconut source)
                example = _coconut_sentinel  #199 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #199 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_39  #199 (line in Coconut source)
                if not _coconut_match_kwargs:  #199 (line in Coconut source)
                    _coconut_match_check_4 = True  #199 (line in Coconut source)
            if _coconut_match_check_4:  #199 (line in Coconut source)
                example = _coconut_match_set_name_example  #199 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Alternative", example)  #199 (line in Coconut source)



        if _coconut_match_check_4 is False:  #194 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def empty_as:', _coconut_match_args)  #194 (line in Coconut source)




class Pure(_coconut.collections.namedtuple("Pure", ('val',)), Polymorphic):  #202 (line in Coconut source)
    """
    pure(x) before it knows what Applicative it's in;
    resolved using the __pure__ method (see asTypeOf)
    """  #206 (line in Coconut source)

    __slots__ = ()  #202 (line in Coconut source)
    _coconut_is_data = True  #202 (line in Coconut source)
    __match_args__ = ('val',)  #202 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #202 (line in Coconut source)
    def __eq__(self, other):  #202 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #202 (line in Coconut source)
    def __hash__(self):  #202 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #202 (line in Coconut source)
    if not TYPE_CHECKING:  #202 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #202 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #202 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #202 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #202 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (val,) = _coconut.data_field_getters(1)  #202 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #202 (line in Coconut source)

    @_coconut_tco  #208 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #208 (line in Coconut source)
        return _coconut_tail_call_of(pure_as)(self.val, example)  #209 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #211 (line in Coconut source)
        return Pure(func(self.val))  #212 (line in Coconut source)


    @_coconut_tco  #214 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #214 (line in Coconut source)
        return _coconut_tail_call_of(func)(self.val)  #215 (line in Coconut source)


    def __call__(self, *args: T.Any, **kwargs: T.Any) -> T.Any:  #217 (line in Coconut source)
        """pure in the function (reader) Applicative ignores its argument"""  #218 (line in Coconut source)
        return self.val  #219 (line in Coconut source)


    def __repr__(self) -> str:  #221 (line in Coconut source)
        return "pure(" + repr(self.val) + ")"  #222 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #222 (line in Coconut source)

class Fail(_coconut.collections.namedtuple("Fail", ('msg',)), Polymorphic):  #225 (line in Coconut source)
    """
    fail(msg) before it knows what MonadFail it's in;
    resolved using the __fail__ method (see asTypeOf)
    """  #229 (line in Coconut source)

    __slots__ = ()  #225 (line in Coconut source)
    _coconut_is_data = True  #225 (line in Coconut source)
    __match_args__ = ('msg',)  #225 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #225 (line in Coconut source)
    def __eq__(self, other):  #225 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #225 (line in Coconut source)
    def __hash__(self):  #225 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #225 (line in Coconut source)
    if not TYPE_CHECKING:  #225 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #225 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #225 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #225 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #225 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #225 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #225 (line in Coconut source)

    @_coconut_tco  #231 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #231 (line in Coconut source)
        return _coconut_tail_call_of(fail_as)(self.msg, example)  #232 (line in Coconut source)


    def __bool__(self) -> bool:  #234 (line in Coconut source)
        return False  #234 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #236 (line in Coconut source)
        return self  #236 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #238 (line in Coconut source)
        return self  #238 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #240 (line in Coconut source)
        return ()  #240 (line in Coconut source)


    def __repr__(self) -> str:  #242 (line in Coconut source)
        return "fail(" + repr(self.msg) + ")"  #243 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #243 (line in Coconut source)

class Deferred(_coconut.collections.namedtuple("Deferred", ('inner', 'op')), Polymorphic):  #246 (line in Coconut source)
    """
    The result of fmap, etc., on a placeholder that can't be applied until
    the placeholder's type is known (like lift(m) or liftIO(io)); resolving
    it resolves inner and then applies op.
    """  #251 (line in Coconut source)

    __slots__ = ()  #246 (line in Coconut source)
    _coconut_is_data = True  #246 (line in Coconut source)
    __match_args__ = ('inner', 'op')  #246 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #246 (line in Coconut source)
    def __eq__(self, other):  #246 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #246 (line in Coconut source)
    def __hash__(self):  #246 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #246 (line in Coconut source)
    if not TYPE_CHECKING:  #246 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #246 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #246 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #246 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #246 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, op,) = _coconut.data_field_getters(2)  #246 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #246 (line in Coconut source)

    @_coconut_tco  #253 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #253 (line in Coconut source)
        return _coconut_tail_call_of(self.op)((asTypeOf)(self.inner, example))  #254 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #256 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #257 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #259 (line in Coconut source)
        return DeferredBind(self, func)  #260 (line in Coconut source)


    def __repr__(self) -> str:  #262 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #262 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #262 (line in Coconut source)

class DeferredBind(_coconut.collections.namedtuple("DeferredBind", ('inner', 'func')), Polymorphic):  #265 (line in Coconut source)
    """
    Like Deferred, for bind: what func returns is resolved at the same type
    as inner, so it's clear by then that it's in that monad.
    """  #269 (line in Coconut source)

    __slots__ = ()  #265 (line in Coconut source)
    _coconut_is_data = True  #265 (line in Coconut source)
    __match_args__ = ('inner', 'func')  #265 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #265 (line in Coconut source)
    def __eq__(self, other):  #265 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #265 (line in Coconut source)
    def __hash__(self):  #265 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #265 (line in Coconut source)
    if not TYPE_CHECKING:  #265 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #265 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #265 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #265 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #265 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, func,) = _coconut.data_field_getters(2)  #265 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #265 (line in Coconut source)

    @_coconut_tco  #271 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #271 (line in Coconut source)
        return _coconut_tail_call_of((bind))(((asTypeOf)(self.inner, example)), (_coconut_base_compose(self.func, (_coconut_complex_partial(asTypeOf, {1: example}, 2, ()), 0, False))))  #272 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #274 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #275 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #277 (line in Coconut source)
        return DeferredBind(self, func)  #278 (line in Coconut source)


    def __repr__(self) -> str:  #280 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #280 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #280 (line in Coconut source)

class ByType(_coconut.collections.namedtuple("ByType", ('name', 'at')), Polymorphic):  #283 (line in Coconut source)
    """
    A class method's result before its type is known, for methods that the
    prelude looks up with a function: at(example) gives it at a type.
    """  #287 (line in Coconut source)

    __slots__ = ()  #283 (line in Coconut source)
    _coconut_is_data = True  #283 (line in Coconut source)
    __match_args__ = ('name', 'at')  #283 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #283 (line in Coconut source)
    def __eq__(self, other):  #283 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #283 (line in Coconut source)
    def __hash__(self):  #283 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #283 (line in Coconut source)
    if not TYPE_CHECKING:  #283 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #283 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #283 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #283 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #283 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, at,) = _coconut.data_field_getters(2)  #283 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #283 (line in Coconut source)

    @_coconut_tco  #289 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #289 (line in Coconut source)
        return _coconut_tail_call_of(self.at)(example)  #290 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #292 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #293 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #295 (line in Coconut source)
        return DeferredBind(self, func)  #296 (line in Coconut source)


    def __repr__(self) -> str:  #298 (line in Coconut source)
        return "<{_coconut_format_0}>".format(_coconut_format_0=(self.name))  #298 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #298 (line in Coconut source)

class Lift(_coconut.collections.namedtuple("Lift", ('m',)), Polymorphic):  #301 (line in Coconut source)
    """
    lift(m) before it knows what monad transformer it's lifting into;
    resolved using the __lift__ method (see asTypeOf)
    """  #305 (line in Coconut source)

    __slots__ = ()  #301 (line in Coconut source)
    _coconut_is_data = True  #301 (line in Coconut source)
    __match_args__ = ('m',)  #301 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #301 (line in Coconut source)
    def __eq__(self, other):  #301 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #301 (line in Coconut source)
    def __hash__(self):  #301 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #301 (line in Coconut source)
    if not TYPE_CHECKING:  #301 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #301 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #301 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #301 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #301 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #301 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #301 (line in Coconut source)

    @_coconut_tco  #307 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #307 (line in Coconut source)
        if (defines)(example, "__lift__"):  #308 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__lift__"))(self.m)  #308 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadTrans", example)  #308 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #310 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #311 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #313 (line in Coconut source)
        return DeferredBind(self, func)  #314 (line in Coconut source)


    def __repr__(self) -> str:  #316 (line in Coconut source)
        return "lift(" + repr(self.m) + ")"  #316 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #316 (line in Coconut source)

class LiftIO(_coconut.collections.namedtuple("LiftIO", ('io',)), Polymorphic):  #319 (line in Coconut source)
    """
    liftIO(io) before it knows what monad it's lifting into;
    resolved using the __liftIO__ method (see asTypeOf)
    """  #323 (line in Coconut source)

    __slots__ = ()  #319 (line in Coconut source)
    _coconut_is_data = True  #319 (line in Coconut source)
    __match_args__ = ('io',)  #319 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #319 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #319 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #319 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #319 (line in Coconut source)
    def __eq__(self, other):  #319 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #319 (line in Coconut source)
    def __hash__(self):  #319 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #319 (line in Coconut source)
    if not TYPE_CHECKING:  #319 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #319 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #319 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #319 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #319 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (io,) = _coconut.data_field_getters(1)  #319 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #319 (line in Coconut source)

    @_coconut_tco  #325 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #325 (line in Coconut source)
        if (defines)(example, "__liftIO__"):  #326 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__liftIO__"))(self.io)  #326 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadIO", example)  #326 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #328 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #329 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #331 (line in Coconut source)
        return DeferredBind(self, func)  #332 (line in Coconut source)


    def __repr__(self) -> str:  #334 (line in Coconut source)
        return "liftIO(" + repr(self.io) + ")"  #334 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #334 (line in Coconut source)

def lift(m: T.Any) -> T.Any:  #337 (line in Coconut source)
    """
    lift :: (MonadTrans t, Monad m) => m a -> t m a
    -- lift is overridden by the static __lift__ method of monad transformers
    """  #341 (line in Coconut source)
    return Lift(m)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift)  #337 (line in Coconut source)


def liftIO(io: T.Any) -> T.Any:  #345 (line in Coconut source)
    """
    liftIO :: MonadIO m => IO a -> m a
    -- liftIO is overridden by the static __liftIO__ method (which IO and
    --  the monad transformers define)
    """  #350 (line in Coconut source)
    return LiftIO(io)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIO)  #345 (line in Coconut source)


class Mempty(_coconut.collections.namedtuple("Mempty", ()), Polymorphic):  #354 (line in Coconut source)
    """
    mempty before it knows what Monoid it's in;
    resolved using the __mempty__ method (see asTypeOf)
    """  #358 (line in Coconut source)

    __slots__ = ()  #354 (line in Coconut source)
    _coconut_is_data = True  #354 (line in Coconut source)
    __match_args__ = ()  #354 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #354 (line in Coconut source)
    def __eq__(self, other):  #354 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #354 (line in Coconut source)
    def __hash__(self):  #354 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #354 (line in Coconut source)
    if not TYPE_CHECKING:  #354 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #354 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #354 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #354 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #354 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #354 (line in Coconut source)

    @_coconut_tco  #360 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #360 (line in Coconut source)
        return _coconut_tail_call_of(mempty_as)(example)  #361 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> T.Any:  #363 (line in Coconut source)
        return other  #363 (line in Coconut source)


    def __repr__(self) -> str:  #365 (line in Coconut source)
        return "mempty"  #365 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #365 (line in Coconut source)

class Empty(_coconut.collections.namedtuple("Empty", ()), Polymorphic):  #368 (line in Coconut source)
    """
    empty before it knows what Alternative it's in;
    resolved using the __empty__ method (see asTypeOf)
    """  #372 (line in Coconut source)

    __slots__ = ()  #368 (line in Coconut source)
    _coconut_is_data = True  #368 (line in Coconut source)
    __match_args__ = ()  #368 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #368 (line in Coconut source)
    def __eq__(self, other):  #368 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #368 (line in Coconut source)
    def __hash__(self):  #368 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #368 (line in Coconut source)
    if not TYPE_CHECKING:  #368 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #368 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #368 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #368 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #368 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #368 (line in Coconut source)

    @_coconut_tco  #374 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #374 (line in Coconut source)
        return _coconut_tail_call_of(empty_as)(example)  #375 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #377 (line in Coconut source)
        return self  #377 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #379 (line in Coconut source)
        return self  #379 (line in Coconut source)


    def __alt__(self, other: T.Any) -> T.Any:  #381 (line in Coconut source)
        return other  #381 (line in Coconut source)


    def __repr__(self) -> str:  #383 (line in Coconut source)
        return "empty"  #383 (line in Coconut source)


#: mempty :: Monoid a => a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #383 (line in Coconut source)

mempty: T.Any = Mempty()  #387 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #387 (line in Coconut source)

#: empty :: Alternative f => f a
empty: T.Any = Empty()  #390 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #390 (line in Coconut source)


def pure(x: T.Any) -> T.Any:  #393 (line in Coconut source)
    """
    pure :: Applicative f => a -> f a
    -- pure is overridden by the __pure__ method;
    --  until it meets a value of a concrete Applicative,
    --  pure(x) is a placeholder that acts like any Applicative
    """  #399 (line in Coconut source)
    return Pure(x)  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure)  #393 (line in Coconut source)


return_ = pure  #403 (line in Coconut source)


def fail(msg: str) -> T.Any:  #406 (line in Coconut source)
    """
    fail :: MonadFail m => String -> m a
    -- fail is overridden by the __fail__ method
    """  #410 (line in Coconut source)
    return Fail(msg)  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail)  #406 (line in Coconut source)


_RESOLUTION_LIMIT = 8  #414 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def _resolve(x: T.Any, y: T.Any, depth: int=0) -> T.Any:  #417 (line in Coconut source)
    while True:  #417 (line in Coconut source)
        if depth < _RESOLUTION_LIMIT and (isinstance)(x, Polymorphic) and not (isinstance)(y, Polymorphic):  #418 (line in Coconut source)
            try:  #419 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #419 (line in Coconut source)
            except _coconut.NameError:  #419 (line in Coconut source)
                _coconut_tre_check_0 = False  #419 (line in Coconut source)
            if _coconut_tre_check_0:  #419 (line in Coconut source)
                (x, y, depth,) = (x.resolve_as(y), y, depth + 1,)  #419 (line in Coconut source)
                continue  #419 (line in Coconut source)
            else:  #419 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.resolve_as(y), y, depth + 1)  #419 (line in Coconut source)

        if (isinstance)(x, Generalizable) and not (isinstance)(y, type(x)) and (defines)(y, "__lift__"):  #420 (line in Coconut source)
            try:  #421 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #421 (line in Coconut source)
            except _coconut.NameError:  #421 (line in Coconut source)
                _coconut_tre_check_0 = False  #421 (line in Coconut source)
            if _coconut_tre_check_0:  #421 (line in Coconut source)
                (x, y, depth,) = (x.generalize(), y, depth,)  #421 (line in Coconut source)
                continue  #421 (line in Coconut source)
            else:  #421 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.generalize(), y, depth)  #421 (line in Coconut source)

        return x  #422 (line in Coconut source)
        return None  #417 (line in Coconut source)


_coconut_recursive_func_0 = _resolve  #417 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve)  #417 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #425 (line in Coconut source)

@_coconut_tco  #425 (line in Coconut source)
def asTypeOf(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #425 (line in Coconut source)
    """
    asTypeOf :: a -> a -> a
    -- asTypeOf(x, y) is x, but with the placeholders pure(...), fail(...),
    --  mempty, and empty resolved to the type of y
    """  #430 (line in Coconut source)
    return _coconut_tail_call_of(_resolve)(x, y)  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTypeOf)  #425 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #434 (line in Coconut source)

def asActionOf(x: _coconut_typevar_A_2, example: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #434 (line in Coconut source)
    """asTypeOf, for running actions, where it's a mistake if x turns out to be something else."""  #435 (line in Coconut source)
    resolved = (asTypeOf)(x, example)  #436 (line in Coconut source)
    if (isinstance)(resolved, type(example)):  #437 (line in Coconut source)
        return resolved  #438 (line in Coconut source)
    hint = (  #439 (line in Coconut source)
        "an action of the monad inside a transformer needs lift or liftIO" if (defines)(resolved, "__bind__")  #440 (line in Coconut source)
        else (  #441 (line in Coconut source)
            "to make a plain value into an action, use pure(value); if it's the result of an await, await binds "  #442 (line in Coconut source)
            + "tighter than any operator, so put parentheses around all of the action, as in await (m `catch` f)"))  #443 (line in Coconut source)
    raise TypeError("expected an action of {_coconut_format_0}, but got {_coconut_format_1!r} ({_coconut_format_2})".format(_coconut_format_0=(type(example).__name__), _coconut_format_1=(resolved), _coconut_format_2=(hint)))  #446 (line in Coconut source)


# Functor:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asActionOf)  #434 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #452 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #452 (line in Coconut source)
class SupportsFmap(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #452 (line in Coconut source)
    """Anything with an __fmap__ method."""  #453 (line in Coconut source)
    def __fmap__(self, func: _coconut_typevar_F_0, /) -> _coconut_typevar_R_0:  #454 (line in Coconut source)
        return bot  #454 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #454 (line in Coconut source)

if TYPE_CHECKING:  #457 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #457 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #457 (line in Coconut source)
    _coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #457 (line in Coconut source)
    _coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #457 (line in Coconut source)
    @_coconut.typing.overload  #457 (line in Coconut source)
    @_coconut_tco  #457 (line in Coconut source)
    def fmap(func: _coconut_typevar_F_1, obj: SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #457 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #457 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #457 (line in Coconut source)
    @_coconut.typing.overload  #457 (line in Coconut source)
    @_coconut_tco  #457 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #457 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #457 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #457 (line in Coconut source)
    @_coconut.typing.overload  #457 (line in Coconut source)
    @_coconut_tco  #457 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Sequence[_coconut_typevar_A_3]) -> _coconut.typing.Sequence[_coconut_typevar_B_0]:  #457 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #457 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #457 (line in Coconut source)
    @_coconut.typing.overload  #457 (line in Coconut source)
    @_coconut_tco  #457 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[str], str], obj: str) -> str:  #457 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #457 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #457 (line in Coconut source)
    @_coconut.typing.overload  #457 (line in Coconut source)
    @_coconut_tco  #457 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: T.Tuple[_coconut_typevar_A_3, ...]) -> T.Tuple[_coconut_typevar_B_0, ...]:  #457 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #457 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #457 (line in Coconut source)
    @_coconut.typing.overload  #457 (line in Coconut source)
    @_coconut_tco  #457 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #457 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #457 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #457 (line in Coconut source)
    @_coconut.typing.overload  #457 (line in Coconut source)
    @_coconut_tco  #457 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Callable[..., _coconut_typevar_A_3]) -> _coconut.typing.Callable[..., _coconut_typevar_B_0]:  #457 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #457 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #457 (line in Coconut source)
    @_coconut.typing.overload  #457 (line in Coconut source)
    @_coconut_tco  #457 (line in Coconut source)
    def fmap(func: T.Any, obj: T.Any) -> T.Any:  #457 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #457 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #457 (line in Coconut source)
    @_coconut_tco  #457 (line in Coconut source)
    def fmap(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #457 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #457 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #457 (line in Coconut source)
else:  #457 (line in Coconut source)
    @_coconut_tco  #457 (line in Coconut source)
    @_coconut_match_params(('0 func, obj', '1 _coconut_match_arg_0, obj'))  #462 (line in Coconut source)
    def fmap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #457 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #457 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #457 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #457 (line in Coconut source)

        if TYPE_CHECKING:  #457 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #457 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #457 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #457 (line in Coconut source)
        if not _coconut_match_check_5:  #472 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #472 (line in Coconut source)
            if TYPE_CHECKING:  #472 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #472 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #472 (line in Coconut source)
                func = _coconut_sentinel  #472 (line in Coconut source)
                obj = _coconut_sentinel  #472 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #472 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #472 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #472 (line in Coconut source)
                if (declares)(_coconut_match_temp_41, "__fmap__"):  #472 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_40  #472 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_41  #472 (line in Coconut source)
                    if not _coconut_match_kwargs:  #472 (line in Coconut source)
                        _coconut_match_check_5 = True  #472 (line in Coconut source)
            if _coconut_match_check_5:  #472 (line in Coconut source)
                func = _coconut_match_set_name_func  #472 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #472 (line in Coconut source)

                return _coconut_tail_call_of(method(obj, "__fmap__"))(func)  #472 (line in Coconut source)

        if not _coconut_match_check_5:  #473 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #473 (line in Coconut source)
            if TYPE_CHECKING:  #473 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #473 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #473 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #473 (line in Coconut source)
                func = _coconut_sentinel  #473 (line in Coconut source)
                obj = _coconut_sentinel  #473 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #473 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #473 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #473 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_43):  #473 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_42  #473 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_43  #473 (line in Coconut source)
                    if not _coconut_match_kwargs:  #473 (line in Coconut source)
                        _coconut_match_check_5 = True  #473 (line in Coconut source)
            if _coconut_match_check_5:  #473 (line in Coconut source)
                func = _coconut_match_set_name_func  #473 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #473 (line in Coconut source)
                if not (defines)(obj, "__fmap__"):  #473 (line in Coconut source)
# (a String is a list of Chars, so this gives back a str only for Char results,
                    return _coconut_forward_compose(obj, func)  #473 (line in Coconut source)

#  where Coconut's fmap would join longer strs or raise on anything else)
                else:  #473 (line in Coconut source)
                    _coconut_match_check_5 = False  #473 (line in Coconut source)

        if not _coconut_match_check_5:  #476 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #476 (line in Coconut source)
            if TYPE_CHECKING:  #476 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #476 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #476 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #476 (line in Coconut source)
                func = _coconut_sentinel  #476 (line in Coconut source)
                obj = _coconut_sentinel  #476 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #476 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #476 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #476 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_45, (str, bytes, bytearray)):  #476 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_44  #476 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_45  #476 (line in Coconut source)
                    if not _coconut_match_kwargs:  #476 (line in Coconut source)
                        _coconut_match_check_5 = True  #476 (line in Coconut source)
            if _coconut_match_check_5:  #476 (line in Coconut source)
                func = _coconut_match_set_name_func  #476 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #476 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(obj, map(func, obj))  #476 (line in Coconut source)

        if not _coconut_match_check_5:  #477 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #477 (line in Coconut source)
            if TYPE_CHECKING:  #477 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #477 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #477 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_sentinel  #477 (line in Coconut source)
                obj = _coconut_sentinel  #477 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #477 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #477 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_46  #477 (line in Coconut source)
                if not _coconut_match_kwargs:  #477 (line in Coconut source)
                    _coconut_match_check_5 = True  #477 (line in Coconut source)
            if _coconut_match_check_5:  #477 (line in Coconut source)
                _coconut_match_check_5 = False  #477 (line in Coconut source)
                if not _coconut_match_check_5:  #477 (line in Coconut source)
                    if _coconut_match_temp_46 is None:  #477 (line in Coconut source)
                        _coconut_match_check_5 = True  #477 (line in Coconut source)
# (what a dict's keys(), values(), and items() give can't be made from anything else)
                if not _coconut_match_check_5:  #477 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_46, (int, float, complex)):  #477 (line in Coconut source)
                        _coconut_match_check_5 = True  #477 (line in Coconut source)


            if _coconut_match_check_5:  #477 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #477 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Functor", obj)  #477 (line in Coconut source)


        if not _coconut_match_check_5:  #479 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #479 (line in Coconut source)
            if TYPE_CHECKING:  #479 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #479 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #479 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #479 (line in Coconut source)
                func = _coconut_sentinel  #479 (line in Coconut source)
                obj = _coconut_sentinel  #479 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #479 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #479 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #479 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_48, _MappingView):  #479 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_47  #479 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_48  #479 (line in Coconut source)
                    if not _coconut_match_kwargs:  #479 (line in Coconut source)
                        _coconut_match_check_5 = True  #479 (line in Coconut source)
            if _coconut_match_check_5:  #479 (line in Coconut source)
                func = _coconut_match_set_name_func  #479 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #479 (line in Coconut source)
# (Coconut's fmap maps a Mapping's items and rebuilds it; Haskell's maps its values)
                return list(map(func, obj))  #479 (line in Coconut source)


        if not _coconut_match_check_5:  #481 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #481 (line in Coconut source)
            if TYPE_CHECKING:  #481 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #481 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #481 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #481 (line in Coconut source)
                func = _coconut_sentinel  #481 (line in Coconut source)
                obj = _coconut_sentinel  #481 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #481 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #481 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #481 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_50, _Mapping):  #481 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_49  #481 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_50  #481 (line in Coconut source)
                    if not _coconut_match_kwargs:  #481 (line in Coconut source)
                        _coconut_match_check_5 = True  #481 (line in Coconut source)
            if _coconut_match_check_5:  #481 (line in Coconut source)
                func = _coconut_match_set_name_func  #481 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #481 (line in Coconut source)
                if not (defines)(obj, "__fmap__"):  #481 (line in Coconut source)

                    if TYPE_CHECKING:  #482 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #482 (line in Coconut source)
                    else:  #482 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #482 (line in Coconut source)
                        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #482 (line in Coconut source)
                            _coconut_match_check_6 = False  #482 (line in Coconut source)
                            if TYPE_CHECKING:  #482 (line in Coconut source)
                                _coconut_match_set_name_k = _coconut_sentinel  #482 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_sentinel  #482 (line in Coconut source)
                                k = _coconut_sentinel  #482 (line in Coconut source)
                                v = _coconut_sentinel  #482 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #482 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #482 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #482 (line in Coconut source)
                                _coconut_match_temp_51 = _coconut_match_args[0]  #482 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list) or _coconut.isinstance(_coconut_match_temp_51, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_51) == 2):  #482 (line in Coconut source)
                                    _coconut_match_set_name_k = _coconut_match_temp_51[0]  #482 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_51[1]  #482 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #482 (line in Coconut source)
                                        _coconut_match_check_6 = True  #482 (line in Coconut source)
                            if _coconut_match_check_6:  #482 (line in Coconut source)
                                k = _coconut_match_set_name_k  #482 (line in Coconut source)
                                v = _coconut_match_set_name_v  #482 (line in Coconut source)
                            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_51, _coconut.str_like_types)):  #482 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, obj `isinstance` _Mapping if not obj `defines` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #482 (line in Coconut source)
                            if _coconut_match_check_6 is False:  #482 (line in Coconut source)
                                raise _coconut_FunctionMatchError('case(func, obj `isinstance` _Mapping if not obj `defines` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)', _coconut_match_args)  #482 (line in Coconut source)
                            return (k, func(v))  #482 (line in Coconut source)

                    return _coconut_tail_call_of(_builtin_fmap)((((lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), obj)  #481 (line in Coconut source)
                else:  #481 (line in Coconut source)
                    _coconut_match_check_5 = False  #481 (line in Coconut source)

        if not _coconut_match_check_5:  #482 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #482 (line in Coconut source)
            if TYPE_CHECKING:  #482 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #482 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #482 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #482 (line in Coconut source)
                func = _coconut_sentinel  #482 (line in Coconut source)
                obj = _coconut_sentinel  #482 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #482 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #482 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #482 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_52  #482 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_53  #482 (line in Coconut source)
                if not _coconut_match_kwargs:  #482 (line in Coconut source)
                    _coconut_match_check_5 = True  #482 (line in Coconut source)
            if _coconut_match_check_5:  #482 (line in Coconut source)
                func = _coconut_match_set_name_func  #482 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #482 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_fmap)(func, obj)  #482 (line in Coconut source)



        if _coconut_match_check_5 is False:  #457 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\fmap[A, B, R, F]:', _coconut_match_args)  #457 (line in Coconut source)




@_coconut_tco  #485 (line in Coconut source)
def fmapConst(x: T.Any, obj: T.Any) -> T.Any:  #485 (line in Coconut source)
    """
    fmapConst :: Functor f => a -> f b -> f a
    fmapConst = (<$)
    """  #489 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(x), obj)  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConst)  #485 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def fmapFlipped(obj: T.Any, func: T.Any) -> T.Any:  #493 (line in Coconut source)
    """
    import Data.Functor
    fmapFlipped :: Functor f => f a -> (a -> b) -> f b
    fmapFlipped = (<&>)
    """  #498 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, obj)  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapFlipped)  #493 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def fmapConstFlipped(obj: T.Any, x: T.Any) -> T.Any:  #502 (line in Coconut source)
    """
    import Data.Functor
    fmapConstFlipped :: Functor f => f a -> b -> f b
    fmapConstFlipped = ($>)
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)(x, obj)  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConstFlipped)  #502 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def void(obj: T.Any) -> T.Any:  #511 (line in Coconut source)
    """
    import Data.Functor
    void :: Functor f => f a -> f ()
    """  #515 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)((), obj)  #516 (line in Coconut source)


# Applicative:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(void)  #511 (line in Coconut source)


@_coconut_tco  #522 (line in Coconut source)
def ap(fs: T.Any, xs: T.Any) -> T.Any:  #522 (line in Coconut source)
    """
    ap :: Applicative f => f (a -> b) -> f a -> f b
    ap = (<*>)
    -- ap is overridden by the __ap__ method;
    --  the default implementation uses bind and fmap
    """  #528 (line in Coconut source)
    if (isinstance)(fs, Generalizable) or (isinstance)(xs, Generalizable):  #529 (line in Coconut source)
# (a placeholder shouldn't resolve to these, since the result might be in a transformer)
        return _coconut_tail_call_of((bind))(fs, (lambda f: fmap(f, xs)))  #531 (line in Coconut source)
    resolved_fs = (asTypeOf)(fs, xs)  #532 (line in Coconut source)
    resolved_xs = (asTypeOf)(xs, resolved_fs)  #533 (line in Coconut source)
    if (defines)(resolved_fs, "__ap__"):  #534 (line in Coconut source)
        return _coconut_tail_call_of(method(resolved_fs, "__ap__"))(resolved_xs)  #535 (line in Coconut source)
    return _coconut_tail_call_of((bind))(resolved_fs, (lambda f: fmap(f, resolved_xs)))  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap)  #522 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #539 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #539 (line in Coconut source)

@_coconut_tco  #539 (line in Coconut source)
def liftA(func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_1], xs: T.Any) -> T.Any:  #539 (line in Coconut source)
    """
    liftA :: Applicative f => (a -> b) -> f a -> f b
    """  #542 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, xs)  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA)  #539 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #546 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #546 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #546 (line in Coconut source)

@_coconut_tco  #546 (line in Coconut source)
def liftA2(func: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_B_2], _coconut_typevar_C_0], xs: T.Any, ys: T.Any) -> T.Any:  #546 (line in Coconut source)
    """
    liftA2 :: Applicative f => (a -> b -> c) -> f a -> f b -> f c
    -- func should be a two-argument (uncurried) function
    """  #550 (line in Coconut source)
    return _coconut_tail_call_of((ap))(fmap(_coconut_partial(_coconut_partial, func), xs), ys)  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2)  #546 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #554 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #554 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #554 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #554 (line in Coconut source)

@_coconut_tco  #554 (line in Coconut source)
def liftA3(func: _coconut.typing.Callable[[_coconut_typevar_A_6, _coconut_typevar_B_3, _coconut_typevar_C_1], _coconut_typevar_D_0], xs: T.Any, ys: T.Any, zs: T.Any) -> T.Any:  #554 (line in Coconut source)
    """
    liftA3 :: Applicative f => (a -> b -> c -> d) -> f a -> f b -> f c -> f d
    """  #557 (line in Coconut source)
    return _coconut_tail_call_of((ap))((ap)(fmap(lambda x: lambda y: lambda z: func(x, y, z), xs), ys), zs)  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA3)  #554 (line in Coconut source)


@_coconut_tco  #561 (line in Coconut source)
def seqAr(xs: T.Any, ys: T.Any) -> T.Any:  #561 (line in Coconut source)
    """
    seqAr :: Applicative f => f a -> f b -> f b
    seqAr = (*>)
    """  #565 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda _, y: y, xs, ys)  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAr)  #561 (line in Coconut source)


@_coconut_tco  #569 (line in Coconut source)
def seqAl(xs: T.Any, ys: T.Any) -> T.Any:  #569 (line in Coconut source)
    """
    seqAl :: Applicative f => f a -> f b -> f a
    seqAl = (<*)
    """  #573 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda x, _: x, xs, ys)  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAl)  #569 (line in Coconut source)


@_coconut_tco  #577 (line in Coconut source)
def _apply_to(x: T.Any, f: T.Any) -> T.Any:  #577 (line in Coconut source)
    return _coconut_tail_call_of(f)(x)  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_to)  #577 (line in Coconut source)


@_coconut_tco  #580 (line in Coconut source)
def apFlipped(xs: T.Any, fs: T.Any) -> T.Any:  #580 (line in Coconut source)
    """
    apFlipped :: Applicative f => f a -> f (a -> b) -> f b
    apFlipped = (<**>)
    """  #584 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(_apply_to, xs, fs)  #585 (line in Coconut source)


# Monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apFlipped)  #580 (line in Coconut source)


_coconut_typevar_F_2 = _coconut.typing.TypeVar("_coconut_typevar_F_2", infer_variance=True)  #591 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #591 (line in Coconut source)
class SupportsBind(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_2, _coconut_typevar_R_2]):  #591 (line in Coconut source)
    """Anything with a __bind__ method."""  #592 (line in Coconut source)
    def __bind__(self, func: _coconut_typevar_F_2, /) -> _coconut_typevar_R_2:  #593 (line in Coconut source)
        return bot  #593 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #593 (line in Coconut source)

def _flat_items(m: T.Any, func: T.Any) -> T.Iterator[T.Any]:  #596 (line in Coconut source)
    return (y for x in m for y in (_foldable_items)(((asTypeOf)(func(x), m))))  #597 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat_items)  #596 (line in Coconut source)


@_coconut_tco  #600 (line in Coconut source)
def _foldable_items(xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #600 (line in Coconut source)
    if (defines)(xs, "__toList__"):  #601 (line in Coconut source)
        return _coconut_tail_call_of(method(xs, "__toList__"))()  #601 (line in Coconut source)
    return xs  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldable_items)  #600 (line in Coconut source)


@_coconut_tco  #604 (line in Coconut source)
def _is_polymorphic_monad(m: T.Any) -> bool:  #604 (line in Coconut source)
    if TYPE_CHECKING:  #605 (line in Coconut source)
        return (isinstance)(m, Polymorphic) and (defines)(m, "__bind__")  #605 (line in Coconut source)
    else:  #605 (line in Coconut source)
        _coconut_tail_operand_2 = (isinstance)(m, Polymorphic)  #605 (line in Coconut source)
        if not _coconut_tail_operand_2:  #605 (line in Coconut source)
            return _coconut_tail_operand_2  #605 (line in Coconut source)
        return _coconut_tail_call_of((defines))(m, "__bind__")  #605 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_polymorphic_monad)  #604 (line in Coconut source)


if TYPE_CHECKING:  #608 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #608 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #608 (line in Coconut source)
    _coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #608 (line in Coconut source)
    _coconut_typevar_F_3 = _coconut.typing.TypeVar("_coconut_typevar_F_3", infer_variance=True)  #608 (line in Coconut source)
    @_coconut.typing.overload  #608 (line in Coconut source)
    @_coconut_tco  #608 (line in Coconut source)
    def bind(m: SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], func: _coconut_typevar_F_3) -> _coconut_typevar_R_3:  #608 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #608 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #608 (line in Coconut source)
    @_coconut.typing.overload  #608 (line in Coconut source)
    @_coconut_tco  #608 (line in Coconut source)
    def bind(m: _coconut.typing.Sequence[_coconut_typevar_A_7], func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut.typing.Sequence[_coconut_typevar_B_4]]) -> _coconut.typing.Sequence[_coconut_typevar_B_4]:  #608 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #608 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #608 (line in Coconut source)
    @_coconut.typing.overload  #608 (line in Coconut source)
    @_coconut_tco  #608 (line in Coconut source)
    def bind(m: T.Tuple[_coconut_typevar_A_7, ...], func: _coconut.typing.Callable[[_coconut_typevar_A_7], T.Tuple[_coconut_typevar_B_4, ...]]) -> T.Tuple[_coconut_typevar_B_4, ...]:  #608 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #608 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #608 (line in Coconut source)
    @_coconut.typing.overload  #608 (line in Coconut source)
    @_coconut_tco  #608 (line in Coconut source)
    def bind(m: T.Any, func: T.Any) -> T.Any:  #608 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #608 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #608 (line in Coconut source)
    @_coconut_tco  #608 (line in Coconut source)
    def bind(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #608 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #608 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #608 (line in Coconut source)
else:  #608 (line in Coconut source)
    @_coconut_tco  #608 (line in Coconut source)
    @_coconut_match_params('0 m, func')  #615 (line in Coconut source)
    def bind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #608 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #608 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #608 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #608 (line in Coconut source)

        if TYPE_CHECKING:  #608 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #608 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #608 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #608 (line in Coconut source)
        if not _coconut_match_check_7:  #620 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #620 (line in Coconut source)
            if TYPE_CHECKING:  #620 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #620 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #620 (line in Coconut source)
                m = _coconut_sentinel  #620 (line in Coconut source)
                func = _coconut_sentinel  #620 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #620 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #620 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #620 (line in Coconut source)
                if (_is_polymorphic_monad)(_coconut_match_temp_54):  #620 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_54  #620 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_55  #620 (line in Coconut source)
                    if not _coconut_match_kwargs:  #620 (line in Coconut source)
                        _coconut_match_check_7 = True  #620 (line in Coconut source)
            if _coconut_match_check_7:  #620 (line in Coconut source)
                m = _coconut_match_set_name_m  #620 (line in Coconut source)
                func = _coconut_match_set_name_func  #620 (line in Coconut source)
# (these resolve func's placeholders themselves, since func might return an
                return _coconut_tail_call_of(method(m, "__bind__"))(func)  #620 (line in Coconut source)

#  action of a monad transformer)

        if not _coconut_match_check_7:  #623 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #623 (line in Coconut source)
            if TYPE_CHECKING:  #623 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #623 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #623 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #623 (line in Coconut source)
                m = _coconut_sentinel  #623 (line in Coconut source)
                func = _coconut_sentinel  #623 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #623 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #623 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #623 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_56, Generalizable):  #623 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_56  #623 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_57  #623 (line in Coconut source)
                    if not _coconut_match_kwargs:  #623 (line in Coconut source)
                        _coconut_match_check_7 = True  #623 (line in Coconut source)
            if _coconut_match_check_7:  #623 (line in Coconut source)
                m = _coconut_match_set_name_m  #623 (line in Coconut source)
                func = _coconut_match_set_name_func  #623 (line in Coconut source)
# (the other cases resolve func's placeholders, like pure(x), against m)
                return _coconut_tail_call_of(m.__bind__)(func)  #623 (line in Coconut source)


        if not _coconut_match_check_7:  #625 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #625 (line in Coconut source)
            if TYPE_CHECKING:  #625 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #625 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #625 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #625 (line in Coconut source)
                m = _coconut_sentinel  #625 (line in Coconut source)
                func = _coconut_sentinel  #625 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #625 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #625 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #625 (line in Coconut source)
                if (defines)(_coconut_match_temp_58, "__bind__"):  #625 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_58  #625 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_59  #625 (line in Coconut source)
                    if not _coconut_match_kwargs:  #625 (line in Coconut source)
                        _coconut_match_check_7 = True  #625 (line in Coconut source)
            if _coconut_match_check_7:  #625 (line in Coconut source)
                m = _coconut_match_set_name_m  #625 (line in Coconut source)
                func = _coconut_match_set_name_func  #625 (line in Coconut source)

                return _coconut_tail_call_of(method(m, "__bind__"))(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)))  #625 (line in Coconut source)

        if not _coconut_match_check_7:  #626 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #626 (line in Coconut source)
            if TYPE_CHECKING:  #626 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #626 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #626 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #626 (line in Coconut source)
                m = _coconut_sentinel  #626 (line in Coconut source)
                func = _coconut_sentinel  #626 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #626 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #626 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #626 (line in Coconut source)
                if (defines)(_coconut_match_temp_60, "__join__"):  #626 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_60  #626 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_61  #626 (line in Coconut source)
                    if not _coconut_match_kwargs:  #626 (line in Coconut source)
                        _coconut_match_check_7 = True  #626 (line in Coconut source)
            if _coconut_match_check_7:  #626 (line in Coconut source)
                m = _coconut_match_set_name_m  #626 (line in Coconut source)
                func = _coconut_match_set_name_func  #626 (line in Coconut source)

                return _coconut_tail_call_of(method(fmap(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)), m), "__join__"))()  #626 (line in Coconut source)

        if not _coconut_match_check_7:  #627 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #627 (line in Coconut source)
            if TYPE_CHECKING:  #627 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #627 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #627 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #627 (line in Coconut source)
                m = _coconut_sentinel  #627 (line in Coconut source)
                func = _coconut_sentinel  #627 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #627 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #627 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #627 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_62):  #627 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_62  #627 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_63  #627 (line in Coconut source)
                    if not _coconut_match_kwargs:  #627 (line in Coconut source)
                        _coconut_match_check_7 = True  #627 (line in Coconut source)
            if _coconut_match_check_7:  #627 (line in Coconut source)
                m = _coconut_match_set_name_m  #627 (line in Coconut source)
                func = _coconut_match_set_name_func  #627 (line in Coconut source)

                return _coconut_tail_call_of(m.and_then)(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)))  #627 (line in Coconut source)

        if not _coconut_match_check_7:  #628 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #628 (line in Coconut source)
            if TYPE_CHECKING:  #628 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #628 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #628 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #628 (line in Coconut source)
                m = _coconut_sentinel  #628 (line in Coconut source)
                func = _coconut_sentinel  #628 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #628 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #628 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #628 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_64):  #628 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_64  #628 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_65  #628 (line in Coconut source)
                    if not _coconut_match_kwargs:  #628 (line in Coconut source)
                        _coconut_match_check_7 = True  #628 (line in Coconut source)
            if _coconut_match_check_7:  #628 (line in Coconut source)
                m = _coconut_match_set_name_m  #628 (line in Coconut source)
                func = _coconut_match_set_name_func  #628 (line in Coconut source)

                return lambda r: func(m(r))(r)  #628 (line in Coconut source)

        if not _coconut_match_check_7:  #629 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #629 (line in Coconut source)
            if TYPE_CHECKING:  #629 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #629 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #629 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #629 (line in Coconut source)
                m = _coconut_sentinel  #629 (line in Coconut source)
                func = _coconut_sentinel  #629 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #629 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #629 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #629 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_66, _Iterator):  #629 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_66  #629 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_67  #629 (line in Coconut source)
                    if not _coconut_match_kwargs:  #629 (line in Coconut source)
                        _coconut_match_check_7 = True  #629 (line in Coconut source)
            if _coconut_match_check_7:  #629 (line in Coconut source)
                m = _coconut_match_set_name_m  #629 (line in Coconut source)
                func = _coconut_match_set_name_func  #629 (line in Coconut source)

                return _coconut_tail_call_of(_flat_items)(m, func)  #629 (line in Coconut source)

        if not _coconut_match_check_7:  #630 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #630 (line in Coconut source)
            if TYPE_CHECKING:  #630 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #630 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #630 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #630 (line in Coconut source)
                m = _coconut_sentinel  #630 (line in Coconut source)
                func = _coconut_sentinel  #630 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #630 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #630 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #630 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_68, _Iterable):  #630 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_68  #630 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_69  #630 (line in Coconut source)
                    if not _coconut_match_kwargs:  #630 (line in Coconut source)
                        _coconut_match_check_7 = True  #630 (line in Coconut source)
            if _coconut_match_check_7:  #630 (line in Coconut source)
                m = _coconut_match_set_name_m  #630 (line in Coconut source)
                func = _coconut_match_set_name_func  #630 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(m, _flat_items(m, func))  #630 (line in Coconut source)

        if not _coconut_match_check_7:  #631 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #631 (line in Coconut source)
            if TYPE_CHECKING:  #631 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #631 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #631 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #631 (line in Coconut source)
                m = _coconut_sentinel  #631 (line in Coconut source)
                func = _coconut_sentinel  #631 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #631 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #631 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #631 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_70  #631 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_71  #631 (line in Coconut source)
                if not _coconut_match_kwargs:  #631 (line in Coconut source)
                    _coconut_match_check_7 = True  #631 (line in Coconut source)
            if _coconut_match_check_7:  #631 (line in Coconut source)
                m = _coconut_match_set_name_m  #631 (line in Coconut source)
                func = _coconut_match_set_name_func  #631 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Monad", m)  #631 (line in Coconut source)



        if _coconut_match_check_7 is False:  #608 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bind[A, B, R, F]:', _coconut_match_args)  #608 (line in Coconut source)




@_coconut_tco  #634 (line in Coconut source)
def bindFrom(func: T.Any, m: T.Any) -> T.Any:  #634 (line in Coconut source)
    """
    bindFrom :: Monad m => (a -> m b) -> m a -> m b
    bindFrom = (=<<)
    """  #638 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, func)  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindFrom)  #634 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #642 (line in Coconut source)

@_coconut_tco  #642 (line in Coconut source)
def seqM(m1: T.Any, m2: _coconut_typevar_M_0) -> _coconut_typevar_M_0:  #642 (line in Coconut source)
    """
    seqM :: Monad m => m a -> m b -> m b
    seqM = (>>)
    """  #646 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda _: m2))  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqM)  #642 (line in Coconut source)


@_coconut_tco  #650 (line in Coconut source)
def join(mm: T.Any) -> T.Any:  #650 (line in Coconut source)
    """
    join :: Monad m => m (m a) -> m a
    -- join is overridden by the __join__ method, if there is one,
    --  and is otherwise bind(mm, id)
    """  #655 (line in Coconut source)
    if (defines)(mm, "__join__") and not (defines)(mm, "__bind__"):  #656 (line in Coconut source)
        return _coconut_tail_call_of(method(mm, "__join__"))()  #656 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mm, ident)  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #650 (line in Coconut source)


def kleisli(f: T.Any, g: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #659 (line in Coconut source)
    """
    kleisli :: Monad m => (a -> m b) -> (b -> m c) -> a -> m c
    kleisli = (>=>)
    """  #663 (line in Coconut source)
    return lambda *args, **kwargs: (bind)(f(*args, **kwargs), g)  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisli)  #659 (line in Coconut source)


@_coconut_tco  #667 (line in Coconut source)
def kleisliFrom(g: T.Any, f: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #667 (line in Coconut source)
    """
    kleisliFrom :: Monad m => (b -> m c) -> (a -> m b) -> a -> m c
    kleisliFrom = (<=<)
    """  #671 (line in Coconut source)
    return _coconut_tail_call_of(kleisli)(f, g)  #672 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisliFrom)  #667 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #675 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #675 (line in Coconut source)

@_coconut_tco  #675 (line in Coconut source)
def liftM(func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_B_5], m: T.Any) -> T.Any:  #675 (line in Coconut source)
    """
    liftM :: Monad m => (a1 -> r) -> m a1 -> m r
    """  #678 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda x: pure(func(x))))  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM)  #675 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #682 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #682 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #682 (line in Coconut source)

@_coconut_tco  #682 (line in Coconut source)
def liftM2(func: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_B_6], _coconut_typevar_C_2], m1: T.Any, m2: T.Any) -> T.Any:  #682 (line in Coconut source)
    """
    liftM2 :: Monad m => (a1 -> a2 -> r) -> m a1 -> m a2 -> m r
    """  #685 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda x: (bind)(m2, (lambda y: pure(func(x, y))))))  #686 (line in Coconut source)


# Semigroup and Monoid:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM2)  #682 (line in Coconut source)


if TYPE_CHECKING:  #692 (line in Coconut source)
    @_coconut_tco  #692 (line in Coconut source)
    def _mappend(x: T.Any, y: T.Any) -> T.Any:  #692 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #692 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #692 (line in Coconut source)
else:  #692 (line in Coconut source)
    @_coconut_tco  #692 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #693 (line in Coconut source)
    def _mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #692 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #692 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #692 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #692 (line in Coconut source)

        if TYPE_CHECKING:  #692 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #692 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #692 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #692 (line in Coconut source)
        if not _coconut_match_check_8:  #695 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #695 (line in Coconut source)
            if TYPE_CHECKING:  #695 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #695 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #695 (line in Coconut source)
                x = _coconut_sentinel  #695 (line in Coconut source)
                y = _coconut_sentinel  #695 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #695 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #695 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #695 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_72  #695 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_73  #695 (line in Coconut source)
                if not _coconut_match_kwargs:  #695 (line in Coconut source)
                    _coconut_match_check_8 = True  #695 (line in Coconut source)
            if _coconut_match_check_8:  #695 (line in Coconut source)
                x = _coconut_match_set_name_x  #695 (line in Coconut source)
                y = _coconut_match_set_name_y  #695 (line in Coconut source)
                if (defines)(x, "__mappend__"):  #695 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__mappend__"))(y)  #695 (line in Coconut source)
                else:  #695 (line in Coconut source)
                    _coconut_match_check_8 = False  #695 (line in Coconut source)

        if not _coconut_match_check_8:  #696 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #696 (line in Coconut source)
            if TYPE_CHECKING:  #696 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #696 (line in Coconut source)
            if _coconut_match_args_len == 2:  #696 (line in Coconut source)
                if _coconut_match_args[0] is None:  #696 (line in Coconut source)
                    if not _coconut_match_kwargs:  #696 (line in Coconut source)
                        _coconut_match_check_8 = True  #696 (line in Coconut source)
            if _coconut_match_check_8:  #696 (line in Coconut source)

                return None  #696 (line in Coconut source)

        if not _coconut_match_check_8:  #697 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #697 (line in Coconut source)
            if TYPE_CHECKING:  #697 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #697 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #697 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #697 (line in Coconut source)
                x = _coconut_sentinel  #697 (line in Coconut source)
                y = _coconut_sentinel  #697 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #697 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #697 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #697 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_74):  #697 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_74  #697 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_75  #697 (line in Coconut source)
                    if not _coconut_match_kwargs:  #697 (line in Coconut source)
                        _coconut_match_check_8 = True  #697 (line in Coconut source)
            if _coconut_match_check_8:  #697 (line in Coconut source)
                x = _coconut_match_set_name_x  #697 (line in Coconut source)
                y = _coconut_match_set_name_y  #697 (line in Coconut source)
                if len(x) == len(y):  #697 (line in Coconut source)

                    return tuple((mappend(a, b) for a, b in zip(x, y)))  #697 (line in Coconut source)
                else:  #697 (line in Coconut source)
                    _coconut_match_check_8 = False  #697 (line in Coconut source)

        if not _coconut_match_check_8:  #698 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #698 (line in Coconut source)
            if TYPE_CHECKING:  #698 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #698 (line in Coconut source)
            if _coconut_match_args_len == 2:  #698 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_args[0]):  #698 (line in Coconut source)
                    if not _coconut_match_kwargs:  #698 (line in Coconut source)
                        _coconut_match_check_8 = True  #698 (line in Coconut source)
            if _coconut_match_check_8:  #698 (line in Coconut source)

                raise TypeError("mappend: tuples must have the same length")  #699 (line in Coconut source)

        if not _coconut_match_check_8:  #700 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #700 (line in Coconut source)
            if TYPE_CHECKING:  #700 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #700 (line in Coconut source)
            if _coconut_match_args_len == 2:  #700 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (bool, int, float, complex)):  #700 (line in Coconut source)
                    if not _coconut_match_kwargs:  #700 (line in Coconut source)
                        _coconut_match_check_8 = True  #700 (line in Coconut source)
            if _coconut_match_check_8:  #700 (line in Coconut source)

                raise TypeError(  #701 (line in Coconut source)
                    "numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #702 (line in Coconut source)

        if not _coconut_match_check_8:  #704 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #704 (line in Coconut source)
            if TYPE_CHECKING:  #704 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #704 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #704 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #704 (line in Coconut source)
                x = _coconut_sentinel  #704 (line in Coconut source)
                y = _coconut_sentinel  #704 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #704 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #704 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #704 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_76, (str, bytes, list)):  #704 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_76  #704 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_77  #704 (line in Coconut source)
                    if not _coconut_match_kwargs:  #704 (line in Coconut source)
                        _coconut_match_check_8 = True  #704 (line in Coconut source)
            if _coconut_match_check_8:  #704 (line in Coconut source)
                x = _coconut_match_set_name_x  #704 (line in Coconut source)
                y = _coconut_match_set_name_y  #704 (line in Coconut source)

                return x + y  #704 (line in Coconut source)

        if not _coconut_match_check_8:  #705 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #705 (line in Coconut source)
            if TYPE_CHECKING:  #705 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #705 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #705 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #705 (line in Coconut source)
                x = _coconut_sentinel  #705 (line in Coconut source)
                y = _coconut_sentinel  #705 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #705 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #705 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #705 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_78, (set, frozenset)):  #705 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_78  #705 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_79  #705 (line in Coconut source)
                    if not _coconut_match_kwargs:  #705 (line in Coconut source)
                        _coconut_match_check_8 = True  #705 (line in Coconut source)
            if _coconut_match_check_8:  #705 (line in Coconut source)
                x = _coconut_match_set_name_x  #705 (line in Coconut source)
                y = _coconut_match_set_name_y  #705 (line in Coconut source)

                return x | y  #705 (line in Coconut source)

        if not _coconut_match_check_8:  #706 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #706 (line in Coconut source)
            if TYPE_CHECKING:  #706 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #706 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #706 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #706 (line in Coconut source)
                x = _coconut_sentinel  #706 (line in Coconut source)
                y = _coconut_sentinel  #706 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #706 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #706 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #706 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_80, _Mapping):  #706 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_80  #706 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_81  #706 (line in Coconut source)
                    if not _coconut_match_kwargs:  #706 (line in Coconut source)
                        _coconut_match_check_8 = True  #706 (line in Coconut source)
            if _coconut_match_check_8:  #706 (line in Coconut source)
                x = _coconut_match_set_name_x  #706 (line in Coconut source)
                y = _coconut_match_set_name_y  #706 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, (flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: y.items(), lambda: x.items()))))  #706 (line in Coconut source)

        if not _coconut_match_check_8:  #707 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #707 (line in Coconut source)
            if TYPE_CHECKING:  #707 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #707 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #707 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #707 (line in Coconut source)
                f = _coconut_sentinel  #707 (line in Coconut source)
                g = _coconut_sentinel  #707 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #707 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #707 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #707 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_82):  #707 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_82  #707 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_83  #707 (line in Coconut source)
                    if not _coconut_match_kwargs:  #707 (line in Coconut source)
                        _coconut_match_check_8 = True  #707 (line in Coconut source)
            if _coconut_match_check_8:  #707 (line in Coconut source)
                f = _coconut_match_set_name_f  #707 (line in Coconut source)
                g = _coconut_match_set_name_g  #707 (line in Coconut source)

                return lambda *args, **kwargs: mappend(f(*args, **kwargs), g(*args, **kwargs))  #707 (line in Coconut source)

        if not _coconut_match_check_8:  #708 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #708 (line in Coconut source)
            if TYPE_CHECKING:  #708 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #708 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #708 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #708 (line in Coconut source)
                x = _coconut_sentinel  #708 (line in Coconut source)
                y = _coconut_sentinel  #708 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #708 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #708 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #708 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_84, _Iterator):  #708 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_84  #708 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_85  #708 (line in Coconut source)
                    if not _coconut_match_kwargs:  #708 (line in Coconut source)
                        _coconut_match_check_8 = True  #708 (line in Coconut source)
            if _coconut_match_check_8:  #708 (line in Coconut source)
                x = _coconut_match_set_name_x  #708 (line in Coconut source)
                y = _coconut_match_set_name_y  #708 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #708 (line in Coconut source)

        if not _coconut_match_check_8:  #709 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #709 (line in Coconut source)
            if TYPE_CHECKING:  #709 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #709 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #709 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #709 (line in Coconut source)
                x = _coconut_sentinel  #709 (line in Coconut source)
                y = _coconut_sentinel  #709 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #709 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #709 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #709 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_86, _Iterable):  #709 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_86  #709 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_87  #709 (line in Coconut source)
                    if not _coconut_match_kwargs:  #709 (line in Coconut source)
                        _coconut_match_check_8 = True  #709 (line in Coconut source)
            if _coconut_match_check_8:  #709 (line in Coconut source)
                x = _coconut_match_set_name_x  #709 (line in Coconut source)
                y = _coconut_match_set_name_y  #709 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #709 (line in Coconut source)

        if not _coconut_match_check_8:  #710 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #710 (line in Coconut source)
            if TYPE_CHECKING:  #710 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #710 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #710 (line in Coconut source)
                x = _coconut_sentinel  #710 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #710 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #710 (line in Coconut source)
                if not _coconut_match_kwargs:  #710 (line in Coconut source)
                    _coconut_match_check_8 = True  #710 (line in Coconut source)
            if _coconut_match_check_8:  #710 (line in Coconut source)
                x = _coconut_match_set_name_x  #710 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Semigroup", x)  #710 (line in Coconut source)



        if _coconut_match_check_8 is False:  #692 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mappend:', _coconut_match_args)  #692 (line in Coconut source)




if TYPE_CHECKING:  #713 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #713 (line in Coconut source)
    def mappend(x: _coconut_typevar_A_10, y: _coconut_typevar_A_10) -> _coconut_typevar_A_10:  #713 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #713 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #713 (line in Coconut source)
else:  #713 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #713 (line in Coconut source)
    def mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #713 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #713 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #713 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #713 (line in Coconut source)

        if TYPE_CHECKING:  #713 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #713 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #713 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #713 (line in Coconut source)
        if not _coconut_match_check_9:  #723 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #723 (line in Coconut source)
            if TYPE_CHECKING:  #723 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #723 (line in Coconut source)
                y = _coconut_sentinel  #723 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #723 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[0]  #723 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #723 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_88, Mempty):  #723 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_data_fields(_coconut_match_temp_88, Mempty, 'Mempty', 0)  #723 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_89  #723 (line in Coconut source)
                    if _coconut_match_temp_90 is not None:  #723 (line in Coconut source)
                        if not _coconut_match_kwargs:  #723 (line in Coconut source)
                            _coconut_match_check_9 = True  #723 (line in Coconut source)
            if _coconut_match_check_9:  #723 (line in Coconut source)
                y = _coconut_match_set_name_y  #723 (line in Coconut source)

                return y  #723 (line in Coconut source)

        if not _coconut_match_check_9:  #724 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #724 (line in Coconut source)
            if TYPE_CHECKING:  #724 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #724 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #724 (line in Coconut source)
                x = _coconut_sentinel  #724 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #724 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #724 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[1]  #724 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_91, Mempty):  #724 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_data_fields(_coconut_match_temp_91, Mempty, 'Mempty', 0)  #724 (line in Coconut source)
                    if _coconut_match_temp_92 is not None:  #724 (line in Coconut source)
                        if not _coconut_match_kwargs:  #724 (line in Coconut source)
                            _coconut_match_check_9 = True  #724 (line in Coconut source)
            if _coconut_match_check_9:  #724 (line in Coconut source)
                x = _coconut_match_set_name_x  #724 (line in Coconut source)

                return x  #724 (line in Coconut source)

        if not _coconut_match_check_9:  #725 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #725 (line in Coconut source)
            if TYPE_CHECKING:  #725 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #725 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #725 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #725 (line in Coconut source)
                x = _coconut_sentinel  #725 (line in Coconut source)
                y = _coconut_sentinel  #725 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #725 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #725 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #725 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_93  #725 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_94  #725 (line in Coconut source)
                if not _coconut_match_kwargs:  #725 (line in Coconut source)
                    _coconut_match_check_9 = True  #725 (line in Coconut source)
            if _coconut_match_check_9:  #725 (line in Coconut source)
                x = _coconut_match_set_name_x  #725 (line in Coconut source)
                y = _coconut_match_set_name_y  #725 (line in Coconut source)

                return (lambda rx: _mappend(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #725 (line in Coconut source)



        if _coconut_match_check_9 is False:  #713 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mappend[A]:', _coconut_match_args)  #713 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #728 (line in Coconut source)

def mconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #728 (line in Coconut source)
    """
    mconcat :: Monoid a => [a] -> a
    """  #731 (line in Coconut source)
    return (reduce)(lambda acc, x: mappend(x, acc), reversed(tuple(xs)), mempty)  #732 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #728 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #735 (line in Coconut source)

def sconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> _coconut_typevar_A_12:  #735 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #738 (line in Coconut source)
    return reduce(mappend, xs)  #739 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #735 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #742 (line in Coconut source)

@_coconut_tco  #742 (line in Coconut source)
def stimes(n: int, x: _coconut_typevar_A_13) -> _coconut_typevar_A_13:  #742 (line in Coconut source)
    """
    stimes :: (Integral b, Semigroup a) => b -> a -> a
    """  #745 (line in Coconut source)
    if n <= 0:  #746 (line in Coconut source)
        raise ValueError("stimes: positive multiplier expected")  #747 (line in Coconut source)
    return _coconut_tail_call_of((sconcat))((x,) * n)  #748 (line in Coconut source)


# Alternative and MonadPlus:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimes)  #742 (line in Coconut source)


if TYPE_CHECKING:  #754 (line in Coconut source)
    @_coconut_tco  #754 (line in Coconut source)
    def _alt(x: T.Any, y: T.Any) -> T.Any:  #754 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #754 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #754 (line in Coconut source)
else:  #754 (line in Coconut source)
    @_coconut_tco  #754 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #755 (line in Coconut source)
    def _alt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #754 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #754 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #754 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #754 (line in Coconut source)

        if TYPE_CHECKING:  #754 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #754 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #754 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #754 (line in Coconut source)
        if not _coconut_match_check_10:  #757 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #757 (line in Coconut source)
            if TYPE_CHECKING:  #757 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #757 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #757 (line in Coconut source)
                x = _coconut_sentinel  #757 (line in Coconut source)
                y = _coconut_sentinel  #757 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #757 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #757 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #757 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_95  #757 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_96  #757 (line in Coconut source)
                if not _coconut_match_kwargs:  #757 (line in Coconut source)
                    _coconut_match_check_10 = True  #757 (line in Coconut source)
            if _coconut_match_check_10:  #757 (line in Coconut source)
                x = _coconut_match_set_name_x  #757 (line in Coconut source)
                y = _coconut_match_set_name_y  #757 (line in Coconut source)
                if (defines)(x, "__alt__"):  #757 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__alt__"))(y)  #757 (line in Coconut source)
                else:  #757 (line in Coconut source)
                    _coconut_match_check_10 = False  #757 (line in Coconut source)

        if not _coconut_match_check_10:  #758 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #758 (line in Coconut source)
            if TYPE_CHECKING:  #758 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #758 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #758 (line in Coconut source)
                y = _coconut_sentinel  #758 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #758 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (Fail, Empty)):  #758 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #758 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_97  #758 (line in Coconut source)
                    if not _coconut_match_kwargs:  #758 (line in Coconut source)
                        _coconut_match_check_10 = True  #758 (line in Coconut source)
            if _coconut_match_check_10:  #758 (line in Coconut source)
                y = _coconut_match_set_name_y  #758 (line in Coconut source)

                return y  #758 (line in Coconut source)

        if not _coconut_match_check_10:  #759 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #759 (line in Coconut source)
            if TYPE_CHECKING:  #759 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #759 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #759 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #759 (line in Coconut source)
                x = _coconut_sentinel  #759 (line in Coconut source)
                y = _coconut_sentinel  #759 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #759 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #759 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #759 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_98, Polymorphic):  #759 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_98  #759 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_99  #759 (line in Coconut source)
                    if not _coconut_match_kwargs:  #759 (line in Coconut source)
                        _coconut_match_check_10 = True  #759 (line in Coconut source)
            if _coconut_match_check_10:  #759 (line in Coconut source)
                x = _coconut_match_set_name_x  #759 (line in Coconut source)
                y = _coconut_match_set_name_y  #759 (line in Coconut source)

                return ByType("<|>", lambda example: alt((asTypeOf)(x, example), (asTypeOf)(y, example)))  #759 (line in Coconut source)

        if not _coconut_match_check_10:  #760 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #760 (line in Coconut source)
            if TYPE_CHECKING:  #760 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #760 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #760 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #760 (line in Coconut source)
                x = _coconut_sentinel  #760 (line in Coconut source)
                y = _coconut_sentinel  #760 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #760 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #760 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #760 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_100, (str, bytes, list, tuple)):  #760 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_100  #760 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_101  #760 (line in Coconut source)
                    if not _coconut_match_kwargs:  #760 (line in Coconut source)
                        _coconut_match_check_10 = True  #760 (line in Coconut source)
            if _coconut_match_check_10:  #760 (line in Coconut source)
                x = _coconut_match_set_name_x  #760 (line in Coconut source)
                y = _coconut_match_set_name_y  #760 (line in Coconut source)

                return x + y  #760 (line in Coconut source)

        if not _coconut_match_check_10:  #761 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #761 (line in Coconut source)
            if TYPE_CHECKING:  #761 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #761 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #761 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #761 (line in Coconut source)
                x = _coconut_sentinel  #761 (line in Coconut source)
                y = _coconut_sentinel  #761 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #761 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #761 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #761 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_102, _Iterator):  #761 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_102  #761 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_103  #761 (line in Coconut source)
                    if not _coconut_match_kwargs:  #761 (line in Coconut source)
                        _coconut_match_check_10 = True  #761 (line in Coconut source)
            if _coconut_match_check_10:  #761 (line in Coconut source)
                x = _coconut_match_set_name_x  #761 (line in Coconut source)
                y = _coconut_match_set_name_y  #761 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #761 (line in Coconut source)

        if not _coconut_match_check_10:  #762 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #762 (line in Coconut source)
            if TYPE_CHECKING:  #762 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #762 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #762 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #762 (line in Coconut source)
                x = _coconut_sentinel  #762 (line in Coconut source)
                y = _coconut_sentinel  #762 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #762 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #762 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #762 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_104, _Iterable):  #762 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_104  #762 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_105  #762 (line in Coconut source)
                    if not _coconut_match_kwargs:  #762 (line in Coconut source)
                        _coconut_match_check_10 = True  #762 (line in Coconut source)
            if _coconut_match_check_10:  #762 (line in Coconut source)
                x = _coconut_match_set_name_x  #762 (line in Coconut source)
                y = _coconut_match_set_name_y  #762 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #762 (line in Coconut source)

        if not _coconut_match_check_10:  #763 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #763 (line in Coconut source)
            if TYPE_CHECKING:  #763 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #763 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #763 (line in Coconut source)
                x = _coconut_sentinel  #763 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #763 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #763 (line in Coconut source)
                if not _coconut_match_kwargs:  #763 (line in Coconut source)
                    _coconut_match_check_10 = True  #763 (line in Coconut source)
            if _coconut_match_check_10:  #763 (line in Coconut source)
                x = _coconut_match_set_name_x  #763 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Alternative", x)  #763 (line in Coconut source)



        if _coconut_match_check_10 is False:  #754 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alt:', _coconut_match_args)  #754 (line in Coconut source)




if TYPE_CHECKING:  #766 (line in Coconut source)
    @_coconut_tco  #766 (line in Coconut source)
    def alt(x: T.Any, y: T.Any) -> T.Any:  #766 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #766 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #766 (line in Coconut source)
else:  #766 (line in Coconut source)
    @_coconut_tco  #766 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #772 (line in Coconut source)
    def alt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #766 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #766 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #766 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #766 (line in Coconut source)
        while True:  #766 (line in Coconut source)

            _coconut_match_check_11 = False  # type: _coconut.bool  #766 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #766 (line in Coconut source)

            if TYPE_CHECKING:  #766 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #766 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #766 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #766 (line in Coconut source)
            if not _coconut_match_check_11:  #774 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #774 (line in Coconut source)
                if TYPE_CHECKING:  #774 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #774 (line in Coconut source)
                    y = _coconut_sentinel  #774 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #774 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_match_args[0]  #774 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #774 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_106, Empty):  #774 (line in Coconut source)
                        _coconut_match_temp_108 = _coconut_match_data_fields(_coconut_match_temp_106, Empty, 'Empty', 0)  #774 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_107  #774 (line in Coconut source)
                        if _coconut_match_temp_108 is not None:  #774 (line in Coconut source)
                            if not _coconut_match_kwargs:  #774 (line in Coconut source)
                                _coconut_match_check_11 = True  #774 (line in Coconut source)
                if _coconut_match_check_11:  #774 (line in Coconut source)
                    y = _coconut_match_set_name_y  #774 (line in Coconut source)

                    return y  #774 (line in Coconut source)

            if not _coconut_match_check_11:  #775 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #775 (line in Coconut source)
                if TYPE_CHECKING:  #775 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #775 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #775 (line in Coconut source)
                    x = _coconut_sentinel  #775 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #775 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #775 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_args[1]  #775 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_109, Empty):  #775 (line in Coconut source)
                        _coconut_match_temp_110 = _coconut_match_data_fields(_coconut_match_temp_109, Empty, 'Empty', 0)  #775 (line in Coconut source)
                        if _coconut_match_temp_110 is not None:  #775 (line in Coconut source)
                            if not _coconut_match_kwargs:  #775 (line in Coconut source)
                                _coconut_match_check_11 = True  #775 (line in Coconut source)
                if _coconut_match_check_11:  #775 (line in Coconut source)
                    x = _coconut_match_set_name_x  #775 (line in Coconut source)

                    return x  #775 (line in Coconut source)

            if not _coconut_match_check_11:  #776 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #776 (line in Coconut source)
                if TYPE_CHECKING:  #776 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #776 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #776 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #776 (line in Coconut source)
                    x = _coconut_sentinel  #776 (line in Coconut source)
                    y = _coconut_sentinel  #776 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #776 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #776 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #776 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_111, Generalizable):  #776 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_111  #776 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_112  #776 (line in Coconut source)
                        if not _coconut_match_kwargs:  #776 (line in Coconut source)
                            _coconut_match_check_11 = True  #776 (line in Coconut source)
                if _coconut_match_check_11:  #776 (line in Coconut source)
                    x = _coconut_match_set_name_x  #776 (line in Coconut source)
                    y = _coconut_match_set_name_y  #776 (line in Coconut source)

                    try:  #776 (line in Coconut source)
                        _coconut_tre_check_0 = alt is _coconut_recursive_func_1  #776 (line in Coconut source)
                    except _coconut.NameError:  #776 (line in Coconut source)
                        _coconut_tre_check_0 = False  #776 (line in Coconut source)
                    if _coconut_tre_check_0:  #776 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.generalize(), y)  #776 (line in Coconut source)
                        continue  #776 (line in Coconut source)
                    else:  #776 (line in Coconut source)
                        return _coconut_tail_call_of(alt)(x.generalize(), y)  #776 (line in Coconut source)


            if not _coconut_match_check_11:  #777 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #777 (line in Coconut source)
                if TYPE_CHECKING:  #777 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #777 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #777 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #777 (line in Coconut source)
                    x = _coconut_sentinel  #777 (line in Coconut source)
                    y = _coconut_sentinel  #777 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #777 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #777 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #777 (line in Coconut source)
                    if ((isinstance)(_coconut_match_temp_113, Polymorphic)) and ((isinstance)(_coconut_match_temp_114, Generalizable)):  #777 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_113  #777 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_114  #777 (line in Coconut source)
                        if not _coconut_match_kwargs:  #777 (line in Coconut source)
                            _coconut_match_check_11 = True  #777 (line in Coconut source)
                if _coconut_match_check_11:  #777 (line in Coconut source)
                    x = _coconut_match_set_name_x  #777 (line in Coconut source)
                    y = _coconut_match_set_name_y  #777 (line in Coconut source)

                    try:  #777 (line in Coconut source)
                        _coconut_tre_check_0 = alt is _coconut_recursive_func_1  #777 (line in Coconut source)
                    except _coconut.NameError:  #777 (line in Coconut source)
                        _coconut_tre_check_0 = False  #777 (line in Coconut source)
                    if _coconut_tre_check_0:  #777 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x, y.generalize())  #777 (line in Coconut source)
                        continue  #777 (line in Coconut source)
                    else:  #777 (line in Coconut source)
                        return _coconut_tail_call_of(alt)(x, y.generalize())  #777 (line in Coconut source)


            if not _coconut_match_check_11:  #778 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #778 (line in Coconut source)
                if TYPE_CHECKING:  #778 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #778 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #778 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #778 (line in Coconut source)
                    x = _coconut_sentinel  #778 (line in Coconut source)
                    y = _coconut_sentinel  #778 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #778 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #778 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #778 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_115  #778 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_116  #778 (line in Coconut source)
                    if not _coconut_match_kwargs:  #778 (line in Coconut source)
                        _coconut_match_check_11 = True  #778 (line in Coconut source)
                if _coconut_match_check_11:  #778 (line in Coconut source)
                    x = _coconut_match_set_name_x  #778 (line in Coconut source)
                    y = _coconut_match_set_name_y  #778 (line in Coconut source)

                    return (lambda rx: _alt(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #778 (line in Coconut source)



            if _coconut_match_check_11 is False:  #766 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def alt:', _coconut_match_args)  #766 (line in Coconut source)
            return None  #766 (line in Coconut source)

    _coconut_recursive_func_1 = alt  #766 (line in Coconut source)



mplus = alt  #781 (line in Coconut source)

#: mzero :: MonadPlus m => m a
mzero: T.Any = empty  #784 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #784 (line in Coconut source)


@_coconut_tco  #787 (line in Coconut source)
def guard(cond: bool) -> T.Any:  #787 (line in Coconut source)
    """
    guard :: Alternative f => Bool -> f ()
    """  #790 (line in Coconut source)
    if cond:  #791 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #791 (line in Coconut source)
    return empty  #791 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guard)  #787 (line in Coconut source)


@_coconut_tco  #794 (line in Coconut source)
def optional(xs: T.Any) -> T.Any:  #794 (line in Coconut source)
    """
    import Control.Applicative
    optional :: Alternative f => f a -> f (Maybe a)
    """  #798 (line in Coconut source)
    from prelude.base.types import Just  #799 (line in Coconut source)
    from prelude.base.types import nothing  #799 (line in Coconut source)
    return _coconut_tail_call_of((alt))(fmap(Just, xs), pure(nothing))  #800 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #794 (line in Coconut source)


__all__ = [  #803 (line in Coconut source)
    "bot",  #804 (line in Coconut source)
    "Monadic",  #805 (line in Coconut source)
    "Polymorphic",  #806 (line in Coconut source)
    "Pure",  #807 (line in Coconut source)
    "Fail",  #808 (line in Coconut source)
    "Mempty",  #809 (line in Coconut source)
    "Empty",  #810 (line in Coconut source)
    "Deferred",  #811 (line in Coconut source)
    "DeferredBind",  #812 (line in Coconut source)
    "Lift",  #813 (line in Coconut source)
    "LiftIO",  #814 (line in Coconut source)
    "lift",  #815 (line in Coconut source)
    "liftIO",  #816 (line in Coconut source)
    "rebuild",  #817 (line in Coconut source)
    "pure_as",  #818 (line in Coconut source)
    "fail_as",  #819 (line in Coconut source)
    "mempty_as",  #820 (line in Coconut source)
    "empty_as",  #821 (line in Coconut source)
    "mempty",  #822 (line in Coconut source)
    "empty",  #823 (line in Coconut source)
    "pure",  #824 (line in Coconut source)
    "return_",  #825 (line in Coconut source)
    "fail",  #826 (line in Coconut source)
    "asTypeOf",  #827 (line in Coconut source)
    "asActionOf",  #828 (line in Coconut source)
    "SupportsFmap",  #829 (line in Coconut source)
    "fmap",  #830 (line in Coconut source)
    "fmapConst",  #831 (line in Coconut source)
    "fmapFlipped",  #832 (line in Coconut source)
    "fmapConstFlipped",  #833 (line in Coconut source)
    "void",  #834 (line in Coconut source)
    "ap",  #835 (line in Coconut source)
    "liftA",  #836 (line in Coconut source)
    "liftA2",  #837 (line in Coconut source)
    "liftA3",  #838 (line in Coconut source)
    "seqAr",  #839 (line in Coconut source)
    "seqAl",  #840 (line in Coconut source)
    "apFlipped",  #841 (line in Coconut source)
    "SupportsBind",  #842 (line in Coconut source)
    "bind",  #843 (line in Coconut source)
    "bindFrom",  #844 (line in Coconut source)
    "seqM",  #845 (line in Coconut source)
    "join",  #846 (line in Coconut source)
    "kleisli",  #847 (line in Coconut source)
    "kleisliFrom",  #848 (line in Coconut source)
    "liftM",  #849 (line in Coconut source)
    "liftM2",  #850 (line in Coconut source)
    "mappend",  #851 (line in Coconut source)
    "mconcat",  #852 (line in Coconut source)
    "sconcat",  #853 (line in Coconut source)
    "stimes",  #854 (line in Coconut source)
    "alt",  #855 (line in Coconut source)
    "mplus",  #856 (line in Coconut source)
    "mzero",  #857 (line in Coconut source)
    "guard",  #858 (line in Coconut source)
    "optional"]  #859 (line in Coconut source)
