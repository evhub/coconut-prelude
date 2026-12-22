#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf8790981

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
    monad transformer too, as in Haskell, where modify(f) has type m (), and
    of parsers (see base/parsers.coco).
    """  #88 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)

    def generalize(self) -> T.Any:  #91 (line in Coconut source)
        """The same action in any monad that supports it, as a placeholder."""  #92 (line in Coconut source)
        raise NotImplementedError  #93 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #95 (line in Coconut source)
        raise NotImplementedError  #96 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #96 (line in Coconut source)

def _type_of(example: T.Any) -> type:  #99 (line in Coconut source)
    return example if (isinstance)(example, type) else type(example)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_of)  #99 (line in Coconut source)


def _is_plain_tuple(example: T.Any) -> bool:  #103 (line in Coconut source)
    return _type_of(example) is tuple  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_plain_tuple)  #103 (line in Coconut source)


def _is_function(obj: T.Any) -> bool:  #107 (line in Coconut source)
    """Whether obj should get the function (reader) instances."""  #108 (line in Coconut source)
    return callable(obj) and not (isinstance)(obj, (_Iterable, Polymorphic))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_function)  #107 (line in Coconut source)


def _is_subtype(example: T.Any, classes: _coconut.typing.Union[type, T.Tuple[type, ...]]) -> bool:  #112 (line in Coconut source)
    return (issubclass)(_type_of(example), classes)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subtype)  #112 (line in Coconut source)


if TYPE_CHECKING:  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def rebuild(example: T.Any, items: _coconut.typing.Iterable[T.Any]) -> T.Any:  #116 (line in Coconut source)
        """Build a container like example (an instance or a type) holding items."""  #116 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    @_coconut_match_params('0 example, items', {"example": 'T.Any', "items": '_coconut.typing.Iterable[T.Any]', "return": 'T.Any'})  #117 (line in Coconut source)
    def rebuild(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)
        """Build a container like example (an instance or a type) holding items."""  #116 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #116 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

        if TYPE_CHECKING:  #116 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #116 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #116 (line in Coconut source)
        if not _coconut_match_check_0:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
            if TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #120 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #120 (line in Coconut source)
                example = _coconut_sentinel  #120 (line in Coconut source)
                items = _coconut_sentinel  #120 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #120 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #120 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_0  #120 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_1  #120 (line in Coconut source)
                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                    _coconut_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)
                example = _coconut_match_set_name_example  #120 (line in Coconut source)
                items = _coconut_match_set_name_items  #120 (line in Coconut source)
                if _is_subtype(example, str):  #120 (line in Coconut source)

                    chars = tuple(items)  #121 (line in Coconut source)
                    return "".join(chars) if all(((isinstance)(c, str) and len(c) == 1 for c in chars)) else list(chars)  #122 (line in Coconut source)
                else:  #120 (line in Coconut source)
                    _coconut_match_check_0 = False  #120 (line in Coconut source)

        if not _coconut_match_check_0:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #123 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #123 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #123 (line in Coconut source)
                example = _coconut_sentinel  #123 (line in Coconut source)
                items = _coconut_sentinel  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #123 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #123 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_2  #123 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_3  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)
                example = _coconut_match_set_name_example  #123 (line in Coconut source)
                items = _coconut_match_set_name_items  #123 (line in Coconut source)
                if _is_subtype(example, (bytes, bytearray)):  #123 (line in Coconut source)

                    byte_values = tuple(items)  #124 (line in Coconut source)
                    if not all(((isinstance)(b, int) and 0 <= b < 256 for b in byte_values)):  #126 (line in Coconut source)
                        return list(byte_values)  #126 (line in Coconut source)
                    if _is_subtype(example, bytearray):  #127 (line in Coconut source)
                        return _coconut_tail_call_of(bytearray)(byte_values)  #127 (line in Coconut source)
                    return bytes(byte_values)  #128 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut_match_check_0 = False  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #130 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #130 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #130 (line in Coconut source)
                example = _coconut_sentinel  #130 (line in Coconut source)
                items = _coconut_sentinel  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #130 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #130 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  #130 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_5  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)
                example = _coconut_match_set_name_example  #130 (line in Coconut source)
                items = _coconut_match_set_name_items  #130 (line in Coconut source)
                if _is_subtype(example, (range, _MappingView)):  #130 (line in Coconut source)

                    return list(items)  #130 (line in Coconut source)
                else:  #130 (line in Coconut source)
                    _coconut_match_check_0 = False  #130 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #131 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #131 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #131 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  # type: ignore  #131 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  # type: ignore  #131 (line in Coconut source)
                example = _coconut_sentinel  # type: ignore  #131 (line in Coconut source)
                items = _coconut_sentinel  # type: ignore  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  # type: ignore  #131 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  # type: ignore  #131 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  # type: ignore  #131 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_6  # type: ignore  #131 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_7  # type: ignore  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #131 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #131 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #131 (line in Coconut source)
                example = _coconut_match_set_name_example  # type: ignore  #131 (line in Coconut source)
                items = _coconut_match_set_name_items  # type: ignore  #131 (line in Coconut source)
                if _is_subtype(example, _Mapping):  # type: ignore  #131 (line in Coconut source)

                    return _coconut_tail_call_of(_type_of(example))(items)  # type: ignore  #131 (line in Coconut source)
                else:  # type: ignore  #131 (line in Coconut source)
                    _coconut_match_check_0 = False  # type: ignore  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #132 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #132 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #132 (line in Coconut source)
                example = _coconut_sentinel  #132 (line in Coconut source)
                items = _coconut_sentinel  #132 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #132 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #132 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_8  #132 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_9  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)
                example = _coconut_match_set_name_example  #132 (line in Coconut source)
                items = _coconut_match_set_name_items  #132 (line in Coconut source)
                if _is_subtype(example, _Iterator) or not _is_subtype(example, _Iterable):  #132 (line in Coconut source)

                    return iter(tuple(items))  #132 (line in Coconut source)
                else:  #132 (line in Coconut source)
                    _coconut_match_check_0 = False  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
            if TYPE_CHECKING:  #133 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #133 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #133 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #133 (line in Coconut source)
                example = _coconut_sentinel  #133 (line in Coconut source)
                items = _coconut_sentinel  #133 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #133 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #133 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_10  #133 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_11  #133 (line in Coconut source)
                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                    _coconut_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)
                example = _coconut_match_set_name_example  #133 (line in Coconut source)
                items = _coconut_match_set_name_items  #133 (line in Coconut source)

                return makedata(_type_of(example), *items, fallback_to_init=True)  #133 (line in Coconut source)



        if _coconut_match_check_0 is False:  #116 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rebuild:', _coconut_match_args)  #116 (line in Coconut source)




@_coconut_tco  #136 (line in Coconut source)
def is_expected(x: T.Any) -> bool:  #136 (line in Coconut source)
    """
    Whether x is a Coconut Expected. Each separately compiled Coconut package
    has its own Expected class, so this recognizes any of them by interface.
    """  #140 (line in Coconut source)
    if TYPE_CHECKING:  #141 (line in Coconut source)
        return (isinstance)(x, Expected) or (  #141 (line in Coconut source)
            type(x).__name__ == "Expected"  #142 (line in Coconut source)
            and (hasattr)(x, "and_then") and  #143 (line in Coconut source)
            (hasattr)(x, "result_or_else"))  #144 (line in Coconut source)
    else:  #141 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(x, Expected)  #141 (line in Coconut source)
        if _coconut_tail_operand_0:  #142 (line in Coconut source)
            return _coconut_tail_operand_0  #142 (line in Coconut source)
        _coconut_tail_operand_0 = type(x).__name__ == "Expected"  #142 (line in Coconut source)
        if not _coconut_tail_operand_0:  #143 (line in Coconut source)
            return _coconut_tail_operand_0  #143 (line in Coconut source)
        _coconut_tail_operand_0 = (hasattr)(x, "and_then")  #143 (line in Coconut source)
        if not _coconut_tail_operand_0:  #144 (line in Coconut source)
            return _coconut_tail_operand_0  #144 (line in Coconut source)
        return _coconut_tail_call_of((hasattr))(x, "result_or_else")  #144 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_expected)  #136 (line in Coconut source)


def _function_value(example: T.Any) -> bool:  #148 (line in Coconut source)
    """Whether example is a function (rather than a type), for the function instances."""  #149 (line in Coconut source)
    return _is_function(example) and not (isinstance)(example, type)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_value)  #148 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def _iterable_like(example: T.Any) -> bool:  #153 (line in Coconut source)
    """Whether example is an iterable or an iterable type, for the list instances."""  #154 (line in Coconut source)
    if TYPE_CHECKING:  #155 (line in Coconut source)
        return (isinstance)(example, _Iterable) or _is_subtype(example, _Iterable)  #155 (line in Coconut source)
    else:  #155 (line in Coconut source)
        _coconut_tail_operand_1 = (isinstance)(example, _Iterable)  #155 (line in Coconut source)
        if _coconut_tail_operand_1:  #155 (line in Coconut source)
            return _coconut_tail_operand_1  #155 (line in Coconut source)
        return _coconut_tail_call_of(_is_subtype)(example, _Iterable)  #155 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iterable_like)  #153 (line in Coconut source)


if TYPE_CHECKING:  #158 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    def pure_as(x: T.Any, example: T.Any) -> T.Any:  #158 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #158 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #158 (line in Coconut source)
else:  #158 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    @_coconut_match_params('0 x, example', {"x": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #159 (line in Coconut source)
    def pure_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #158 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #158 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)

        if TYPE_CHECKING:  #158 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #158 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #158 (line in Coconut source)
        if not _coconut_match_check_1:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #161 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #161 (line in Coconut source)
                x = _coconut_sentinel  #161 (line in Coconut source)
                example = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #161 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #161 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #161 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_13  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)
                x = _coconut_match_set_name_x  #161 (line in Coconut source)
                example = _coconut_match_set_name_example  #161 (line in Coconut source)
                if (defines)(example, "__pure__"):  #161 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__pure__"))(x)  #161 (line in Coconut source)
                else:  #161 (line in Coconut source)
                    _coconut_match_check_1 = False  #161 (line in Coconut source)

        if not _coconut_match_check_1:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #162 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #162 (line in Coconut source)
                x = _coconut_sentinel  #162 (line in Coconut source)
                example = _coconut_sentinel  #162 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #162 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #162 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_15):  #162 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #162 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_15  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_1 = True  #162 (line in Coconut source)
            if _coconut_match_check_1:  #162 (line in Coconut source)
                x = _coconut_match_set_name_x  #162 (line in Coconut source)
                example = _coconut_match_set_name_example  #162 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(x)  #162 (line in Coconut source)

        if not _coconut_match_check_1:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #163 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #163 (line in Coconut source)
                x = _coconut_sentinel  #163 (line in Coconut source)
                example = _coconut_sentinel  #163 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #163 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #163 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #163 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_17  #163 (line in Coconut source)
                if not _coconut_match_kwargs:  #163 (line in Coconut source)
                    _coconut_match_check_1 = True  #163 (line in Coconut source)
            if _coconut_match_check_1:  #163 (line in Coconut source)
                x = _coconut_match_set_name_x  #163 (line in Coconut source)
                example = _coconut_match_set_name_example  #163 (line in Coconut source)
                if example is Expected:  #163 (line in Coconut source)

                    return _coconut_tail_call_of(Expected)(x)  #163 (line in Coconut source)
                else:  #163 (line in Coconut source)
                    _coconut_match_check_1 = False  #163 (line in Coconut source)

        if not _coconut_match_check_1:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #164 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #164 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #164 (line in Coconut source)
                x = _coconut_sentinel  #164 (line in Coconut source)
                example = _coconut_sentinel  #164 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #164 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #164 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_19):  #164 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #164 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_19  #164 (line in Coconut source)
                    if not _coconut_match_kwargs:  #164 (line in Coconut source)
                        _coconut_match_check_1 = True  #164 (line in Coconut source)
            if _coconut_match_check_1:  #164 (line in Coconut source)
                x = _coconut_match_set_name_x  #164 (line in Coconut source)
                example = _coconut_match_set_name_example  #164 (line in Coconut source)

                return const(x)  #164 (line in Coconut source)

        if not _coconut_match_check_1:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #165 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #165 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #165 (line in Coconut source)
                x = _coconut_sentinel  #165 (line in Coconut source)
                example = _coconut_sentinel  #165 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #165 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #165 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_21):  #165 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #165 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_21  #165 (line in Coconut source)
                    if not _coconut_match_kwargs:  #165 (line in Coconut source)
                        _coconut_match_check_1 = True  #165 (line in Coconut source)
            if _coconut_match_check_1:  #165 (line in Coconut source)
                x = _coconut_match_set_name_x  #165 (line in Coconut source)
                example = _coconut_match_set_name_example  #165 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, (x,))  #165 (line in Coconut source)

        if not _coconut_match_check_1:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #166 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #166 (line in Coconut source)
                example = _coconut_sentinel  #166 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #166 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_22  #166 (line in Coconut source)
                if not _coconut_match_kwargs:  #166 (line in Coconut source)
                    _coconut_match_check_1 = True  #166 (line in Coconut source)
            if _coconut_match_check_1:  #166 (line in Coconut source)
                example = _coconut_match_set_name_example  #166 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Applicative", example)  #166 (line in Coconut source)



        if _coconut_match_check_1 is False:  #158 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pure_as:', _coconut_match_args)  #158 (line in Coconut source)




if TYPE_CHECKING:  #169 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    def fail_as(msg: str, example: T.Any) -> T.Any:  #169 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #169 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #169 (line in Coconut source)
else:  #169 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    @_coconut_match_params('0 msg, example', {"msg": 'str', "example": 'T.Any', "return": 'T.Any'})  #170 (line in Coconut source)
    def fail_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #169 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #169 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #169 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #169 (line in Coconut source)

        if TYPE_CHECKING:  #169 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #169 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #169 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #169 (line in Coconut source)
        if not _coconut_match_check_2:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
            if TYPE_CHECKING:  #172 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #172 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #172 (line in Coconut source)
                msg = _coconut_sentinel  #172 (line in Coconut source)
                example = _coconut_sentinel  #172 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #172 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #172 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_23  #172 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_24  #172 (line in Coconut source)
                if not _coconut_match_kwargs:  #172 (line in Coconut source)
                    _coconut_match_check_2 = True  #172 (line in Coconut source)
            if _coconut_match_check_2:  #172 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #172 (line in Coconut source)
                example = _coconut_match_set_name_example  #172 (line in Coconut source)
                if (defines)(example, "__fail__"):  #172 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__fail__"))(msg)  #172 (line in Coconut source)
                else:  #172 (line in Coconut source)
                    _coconut_match_check_2 = False  #172 (line in Coconut source)

        if not _coconut_match_check_2:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
            if TYPE_CHECKING:  #173 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #173 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #173 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #173 (line in Coconut source)
                msg = _coconut_sentinel  #173 (line in Coconut source)
                example = _coconut_sentinel  #173 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #173 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #173 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_26):  #173 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_25  #173 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_26  #173 (line in Coconut source)
                    if not _coconut_match_kwargs:  #173 (line in Coconut source)
                        _coconut_match_check_2 = True  #173 (line in Coconut source)
            if _coconut_match_check_2:  #173 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #173 (line in Coconut source)
                example = _coconut_match_set_name_example  #173 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(error=ValueError(msg))  #173 (line in Coconut source)

        if not _coconut_match_check_2:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if TYPE_CHECKING:  #174 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #174 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #174 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #174 (line in Coconut source)
                msg = _coconut_sentinel  #174 (line in Coconut source)
                example = _coconut_sentinel  #174 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #174 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #174 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_27  #174 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_28  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                    _coconut_match_check_2 = True  #174 (line in Coconut source)
            if _coconut_match_check_2:  #174 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #174 (line in Coconut source)
                example = _coconut_match_set_name_example  #174 (line in Coconut source)
                if example is Expected:  #174 (line in Coconut source)

                    return _coconut_tail_call_of(Expected)(error=ValueError(msg))  #174 (line in Coconut source)
                else:  #174 (line in Coconut source)
                    _coconut_match_check_2 = False  #174 (line in Coconut source)

        if not _coconut_match_check_2:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #175 (line in Coconut source)
            if TYPE_CHECKING:  #175 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #175 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #175 (line in Coconut source)
                example = _coconut_sentinel  #175 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #175 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_29):  #175 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_29  #175 (line in Coconut source)
                    if not _coconut_match_kwargs:  #175 (line in Coconut source)
                        _coconut_match_check_2 = True  #175 (line in Coconut source)
            if _coconut_match_check_2:  #175 (line in Coconut source)
                example = _coconut_match_set_name_example  #175 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #175 (line in Coconut source)

        if not _coconut_match_check_2:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #176 (line in Coconut source)
            if TYPE_CHECKING:  #176 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #176 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #176 (line in Coconut source)
                msg = _coconut_sentinel  #176 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("msg" not in _coconut_match_kwargs):  #176 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[0]  #176 (line in Coconut source)
                if not _coconut_match_kwargs:  #176 (line in Coconut source)
                    _coconut_match_check_2 = True  #176 (line in Coconut source)
            if _coconut_match_check_2:  #176 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #176 (line in Coconut source)

                raise ValueError(msg)  #177 (line in Coconut source)



        if _coconut_match_check_2 is False:  #169 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fail_as:', _coconut_match_args)  #169 (line in Coconut source)




if TYPE_CHECKING:  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    def mempty_as(example: T.Any) -> T.Any:  #180 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #180 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #180 (line in Coconut source)
else:  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #181 (line in Coconut source)
    def mempty_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #180 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #180 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #180 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #180 (line in Coconut source)

        if TYPE_CHECKING:  #180 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #180 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #180 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #180 (line in Coconut source)
        if not _coconut_match_check_3:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if TYPE_CHECKING:  #183 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #183 (line in Coconut source)
                example = _coconut_sentinel  #183 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #183 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_30  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_3 = True  #183 (line in Coconut source)
            if _coconut_match_check_3:  #183 (line in Coconut source)
                example = _coconut_match_set_name_example  #183 (line in Coconut source)
                if (defines)(example, "__mempty__"):  #183 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__mempty__"))()  #183 (line in Coconut source)
                else:  #183 (line in Coconut source)
                    _coconut_match_check_3 = False  #183 (line in Coconut source)

        if not _coconut_match_check_3:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #184 (line in Coconut source)
            if TYPE_CHECKING:  #184 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #184 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #184 (line in Coconut source)
                example = _coconut_sentinel  #184 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #184 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_31  #184 (line in Coconut source)
                if not _coconut_match_kwargs:  #184 (line in Coconut source)
                    _coconut_match_check_3 = True  #184 (line in Coconut source)
            if _coconut_match_check_3:  #184 (line in Coconut source)
                example = _coconut_match_set_name_example  #184 (line in Coconut source)
                if example is None or example is type(None):  #184 (line in Coconut source)

                    return None  #184 (line in Coconut source)
                else:  #184 (line in Coconut source)
                    _coconut_match_check_3 = False  #184 (line in Coconut source)

        if not _coconut_match_check_3:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
            if TYPE_CHECKING:  #185 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #185 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #185 (line in Coconut source)
                example = _coconut_sentinel  #185 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #185 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_32  #185 (line in Coconut source)
                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                    _coconut_match_check_3 = True  #185 (line in Coconut source)
            if _coconut_match_check_3:  #185 (line in Coconut source)
                example = _coconut_match_set_name_example  #185 (line in Coconut source)
                if _is_plain_tuple(example) and not (isinstance)(example, type):  #185 (line in Coconut source)

                    return tuple((mempty_as(x) for x in example))  #185 (line in Coconut source)
                else:  #185 (line in Coconut source)
                    _coconut_match_check_3 = False  #185 (line in Coconut source)

        if not _coconut_match_check_3:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
            if TYPE_CHECKING:  #186 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #186 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #186 (line in Coconut source)
                example = _coconut_sentinel  #186 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #186 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_33):  #186 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_33  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_3 = True  #186 (line in Coconut source)
            if _coconut_match_check_3:  #186 (line in Coconut source)
                example = _coconut_match_set_name_example  #186 (line in Coconut source)

                return const(mempty)  #186 (line in Coconut source)

        if not _coconut_match_check_3:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #187 (line in Coconut source)
            if TYPE_CHECKING:  #187 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #187 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #187 (line in Coconut source)
                example = _coconut_sentinel  #187 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #187 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_34  #187 (line in Coconut source)
                if not _coconut_match_kwargs:  #187 (line in Coconut source)
                    _coconut_match_check_3 = True  #187 (line in Coconut source)
            if _coconut_match_check_3:  #187 (line in Coconut source)
                example = _coconut_match_set_name_example  #187 (line in Coconut source)
                if _is_subtype(example, (bool, int, float, complex)):  #187 (line in Coconut source)

                    raise TypeError(  #188 (line in Coconut source)
                        "numbers have multiple Monoid instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #189 (line in Coconut source)
                else:  #187 (line in Coconut source)
                    _coconut_match_check_3 = False  #187 (line in Coconut source)

        if not _coconut_match_check_3:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #191 (line in Coconut source)
            if TYPE_CHECKING:  #191 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #191 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #191 (line in Coconut source)
                example = _coconut_sentinel  #191 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #191 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_35):  #191 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_35  #191 (line in Coconut source)
                    if not _coconut_match_kwargs:  #191 (line in Coconut source)
                        _coconut_match_check_3 = True  #191 (line in Coconut source)
            if _coconut_match_check_3:  #191 (line in Coconut source)
                example = _coconut_match_set_name_example  #191 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #191 (line in Coconut source)

        if not _coconut_match_check_3:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #192 (line in Coconut source)
            if TYPE_CHECKING:  #192 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #192 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #192 (line in Coconut source)
                example = _coconut_sentinel  #192 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #192 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_36  #192 (line in Coconut source)
                if not _coconut_match_kwargs:  #192 (line in Coconut source)
                    _coconut_match_check_3 = True  #192 (line in Coconut source)
            if _coconut_match_check_3:  #192 (line in Coconut source)
                example = _coconut_match_set_name_example  #192 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Monoid", example)  #192 (line in Coconut source)



        if _coconut_match_check_3 is False:  #180 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mempty_as:', _coconut_match_args)  #180 (line in Coconut source)




if TYPE_CHECKING:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    def empty_as(example: T.Any) -> T.Any:  #195 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #195 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #195 (line in Coconut source)
else:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #196 (line in Coconut source)
    def empty_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #195 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #195 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

        if TYPE_CHECKING:  #195 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #195 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #195 (line in Coconut source)
        if not _coconut_match_check_4:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #198 (line in Coconut source)
            if TYPE_CHECKING:  #198 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #198 (line in Coconut source)
                example = _coconut_sentinel  #198 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #198 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_37  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_4 = True  #198 (line in Coconut source)
            if _coconut_match_check_4:  #198 (line in Coconut source)
                example = _coconut_match_set_name_example  #198 (line in Coconut source)
                if (defines)(example, "__empty__"):  #198 (line in Coconut source)
# (a monad transformer's: the inner monad's)
                    return _coconut_tail_call_of(method(example, "__empty__"))()  #198 (line in Coconut source)

                else:  #198 (line in Coconut source)
                    _coconut_match_check_4 = False  #198 (line in Coconut source)

        if not _coconut_match_check_4:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #200 (line in Coconut source)
            if TYPE_CHECKING:  #200 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #200 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #200 (line in Coconut source)
                example = _coconut_sentinel  #200 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #200 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_38  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_4 = True  #200 (line in Coconut source)
            if _coconut_match_check_4:  #200 (line in Coconut source)
                example = _coconut_match_set_name_example  #200 (line in Coconut source)
                if (defines)(example, "__controlT__"):  #200 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__controlT__"))(lambda _: empty)  #200 (line in Coconut source)
                else:  #200 (line in Coconut source)
                    _coconut_match_check_4 = False  #200 (line in Coconut source)

        if not _coconut_match_check_4:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #201 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #201 (line in Coconut source)
                example = _coconut_sentinel  #201 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #201 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_39):  #201 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_39  #201 (line in Coconut source)
                    if not _coconut_match_kwargs:  #201 (line in Coconut source)
                        _coconut_match_check_4 = True  #201 (line in Coconut source)
            if _coconut_match_check_4:  #201 (line in Coconut source)
                example = _coconut_match_set_name_example  #201 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #201 (line in Coconut source)

        if not _coconut_match_check_4:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #202 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #202 (line in Coconut source)
                example = _coconut_sentinel  #202 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #202 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_40  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_4 = True  #202 (line in Coconut source)
            if _coconut_match_check_4:  #202 (line in Coconut source)
                example = _coconut_match_set_name_example  #202 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Alternative", example)  #202 (line in Coconut source)



        if _coconut_match_check_4 is False:  #195 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def empty_as:', _coconut_match_args)  #195 (line in Coconut source)




class Pure(_coconut.collections.namedtuple("Pure", ('val',)), Polymorphic):  #205 (line in Coconut source)
    """
    pure(x) before it knows what Applicative it's in;
    resolved using the __pure__ method (see asTypeOf)
    """  #209 (line in Coconut source)

    __slots__ = ()  #205 (line in Coconut source)
    _coconut_is_data = True  #205 (line in Coconut source)
    __match_args__ = ('val',)  #205 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #205 (line in Coconut source)
    def __eq__(self, other):  #205 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #205 (line in Coconut source)
    def __hash__(self):  #205 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #205 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #205 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #205 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #205 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (val,) = _coconut.data_field_getters(1)  #205 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #205 (line in Coconut source)

    @_coconut_tco  #211 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #211 (line in Coconut source)
        return _coconut_tail_call_of(pure_as)(self.val, example)  #212 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #214 (line in Coconut source)
        return Pure(func(self.val))  #215 (line in Coconut source)


    @_coconut_tco  #217 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #217 (line in Coconut source)
        return _coconut_tail_call_of(func)(self.val)  #218 (line in Coconut source)


    def __call__(self, *args: T.Any, **kwargs: T.Any) -> T.Any:  #220 (line in Coconut source)
        """pure in the function (reader) Applicative ignores its argument"""  #221 (line in Coconut source)
        return self.val  #222 (line in Coconut source)


    def __repr__(self) -> str:  #224 (line in Coconut source)
        return "pure(" + repr(self.val) + ")"  #225 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #225 (line in Coconut source)

class Fail(_coconut.collections.namedtuple("Fail", ('msg',)), Polymorphic):  #228 (line in Coconut source)
    """
    fail(msg) before it knows what MonadFail it's in;
    resolved using the __fail__ method (see asTypeOf)
    """  #232 (line in Coconut source)

    __slots__ = ()  #228 (line in Coconut source)
    _coconut_is_data = True  #228 (line in Coconut source)
    __match_args__ = ('msg',)  #228 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #228 (line in Coconut source)
    def __eq__(self, other):  #228 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #228 (line in Coconut source)
    def __hash__(self):  #228 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #228 (line in Coconut source)
    if not TYPE_CHECKING:  #228 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #228 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #228 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #228 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #228 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #228 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #228 (line in Coconut source)

    @_coconut_tco  #234 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #234 (line in Coconut source)
        return _coconut_tail_call_of(fail_as)(self.msg, example)  #235 (line in Coconut source)


    def __bool__(self) -> bool:  #237 (line in Coconut source)
        return False  #237 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #239 (line in Coconut source)
        return self  #239 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #241 (line in Coconut source)
        return self  #241 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #243 (line in Coconut source)
        return ()  #243 (line in Coconut source)


    def __repr__(self) -> str:  #245 (line in Coconut source)
        return "fail(" + repr(self.msg) + ")"  #246 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #246 (line in Coconut source)

class Deferred(_coconut.collections.namedtuple("Deferred", ('inner', 'op')), Polymorphic):  #249 (line in Coconut source)
    """
    The result of fmap, etc., on a placeholder that can't be applied until
    the placeholder's type is known (like lift(m) or liftIO(io)); resolving
    it resolves inner and then applies op.
    """  #254 (line in Coconut source)

    __slots__ = ()  #249 (line in Coconut source)
    _coconut_is_data = True  #249 (line in Coconut source)
    __match_args__ = ('inner', 'op')  #249 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (inner, op,) = _coconut.data_field_getters(2)  #249 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #249 (line in Coconut source)

    @_coconut_tco  #256 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #256 (line in Coconut source)
        return _coconut_tail_call_of(self.op)((asTypeOf)(self.inner, example))  #257 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #259 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #260 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #262 (line in Coconut source)
        return DeferredBind(self, func)  #263 (line in Coconut source)


    def __repr__(self) -> str:  #265 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #265 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #265 (line in Coconut source)

class DeferredBind(_coconut.collections.namedtuple("DeferredBind", ('inner', 'func')), Polymorphic):  #268 (line in Coconut source)
    """
    Like Deferred, for bind: what func returns is resolved at the same type
    as inner, so it's clear by then that it's in that monad.
    """  #272 (line in Coconut source)

    __slots__ = ()  #268 (line in Coconut source)
    _coconut_is_data = True  #268 (line in Coconut source)
    __match_args__ = ('inner', 'func')  #268 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #268 (line in Coconut source)
    def __eq__(self, other):  #268 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #268 (line in Coconut source)
    def __hash__(self):  #268 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #268 (line in Coconut source)
    if not TYPE_CHECKING:  #268 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #268 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #268 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #268 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #268 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, func,) = _coconut.data_field_getters(2)  #268 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #268 (line in Coconut source)

    @_coconut_tco  #274 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #274 (line in Coconut source)
        return _coconut_tail_call_of((bind))(((asTypeOf)(self.inner, example)), (_coconut_base_compose(self.func, (_coconut_complex_partial(asTypeOf, {1: example}, 2, ()), 0, False))))  #275 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #277 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #278 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #280 (line in Coconut source)
        return DeferredBind(self, func)  #281 (line in Coconut source)


    def __repr__(self) -> str:  #283 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #283 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #283 (line in Coconut source)

class ByType(_coconut.collections.namedtuple("ByType", ('name', 'at')), Polymorphic):  #286 (line in Coconut source)
    """
    A class method's result before its type is known, for methods that the
    prelude looks up with a function: at(example) gives it at a type.
    """  #290 (line in Coconut source)

    __slots__ = ()  #286 (line in Coconut source)
    _coconut_is_data = True  #286 (line in Coconut source)
    __match_args__ = ('name', 'at')  #286 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #286 (line in Coconut source)
    def __eq__(self, other):  #286 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #286 (line in Coconut source)
    def __hash__(self):  #286 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #286 (line in Coconut source)
    if not TYPE_CHECKING:  #286 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #286 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #286 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #286 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #286 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, at,) = _coconut.data_field_getters(2)  #286 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #286 (line in Coconut source)

    @_coconut_tco  #292 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #292 (line in Coconut source)
        return _coconut_tail_call_of(self.at)(example)  #293 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #295 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #296 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #298 (line in Coconut source)
        return DeferredBind(self, func)  #299 (line in Coconut source)


    def __repr__(self) -> str:  #301 (line in Coconut source)
        return "<{_coconut_format_0}>".format(_coconut_format_0=(self.name))  #301 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #301 (line in Coconut source)

class Lift(_coconut.collections.namedtuple("Lift", ('m',)), Polymorphic):  #304 (line in Coconut source)
    """
    lift(m) before it knows what monad transformer it's lifting into;
    resolved using the __lift__ method (see asTypeOf)
    """  #308 (line in Coconut source)

    __slots__ = ()  #304 (line in Coconut source)
    _coconut_is_data = True  #304 (line in Coconut source)
    __match_args__ = ('m',)  #304 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #304 (line in Coconut source)
    def __eq__(self, other):  #304 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #304 (line in Coconut source)
    def __hash__(self):  #304 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #304 (line in Coconut source)
    if not TYPE_CHECKING:  #304 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #304 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #304 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #304 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #304 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #304 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #304 (line in Coconut source)

    @_coconut_tco  #310 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #310 (line in Coconut source)
        if (defines)(example, "__lift__"):  #311 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__lift__"))(self.m)  #311 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadTrans", example)  #311 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #313 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #314 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #316 (line in Coconut source)
        return DeferredBind(self, func)  #317 (line in Coconut source)


    def __repr__(self) -> str:  #319 (line in Coconut source)
        return "lift(" + repr(self.m) + ")"  #319 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #319 (line in Coconut source)

class LiftIO(_coconut.collections.namedtuple("LiftIO", ('io',)), Polymorphic):  #322 (line in Coconut source)
    """
    liftIO(io) before it knows what monad it's lifting into;
    resolved using the __liftIO__ method (see asTypeOf)
    """  #326 (line in Coconut source)

    __slots__ = ()  #322 (line in Coconut source)
    _coconut_is_data = True  #322 (line in Coconut source)
    __match_args__ = ('io',)  #322 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #322 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #322 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #322 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #322 (line in Coconut source)
    def __eq__(self, other):  #322 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #322 (line in Coconut source)
    def __hash__(self):  #322 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #322 (line in Coconut source)
    if not TYPE_CHECKING:  #322 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #322 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #322 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #322 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #322 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (io,) = _coconut.data_field_getters(1)  #322 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #322 (line in Coconut source)

    @_coconut_tco  #328 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #328 (line in Coconut source)
        if (defines)(example, "__liftIO__"):  #329 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__liftIO__"))(self.io)  #329 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadIO", example)  #329 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #331 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #332 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #334 (line in Coconut source)
        return DeferredBind(self, func)  #335 (line in Coconut source)


    def __repr__(self) -> str:  #337 (line in Coconut source)
        return "liftIO(" + repr(self.io) + ")"  #337 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #337 (line in Coconut source)

def lift(m: T.Any) -> T.Any:  #340 (line in Coconut source)
    """
    lift :: (MonadTrans t, Monad m) => m a -> t m a
    -- lift is overridden by the static __lift__ method of monad transformers
    """  #344 (line in Coconut source)
    return Lift(m)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift)  #340 (line in Coconut source)


def liftIO(io: T.Any) -> T.Any:  #348 (line in Coconut source)
    """
    liftIO :: MonadIO m => IO a -> m a
    -- liftIO is overridden by the static __liftIO__ method (which IO and
    --  the monad transformers define)
    """  #353 (line in Coconut source)
    return LiftIO(io)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIO)  #348 (line in Coconut source)


class Mempty(_coconut.collections.namedtuple("Mempty", ()), Polymorphic):  #357 (line in Coconut source)
    """
    mempty before it knows what Monoid it's in;
    resolved using the __mempty__ method (see asTypeOf)
    """  #361 (line in Coconut source)

    __slots__ = ()  #357 (line in Coconut source)
    _coconut_is_data = True  #357 (line in Coconut source)
    __match_args__ = ()  #357 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #357 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #357 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #357 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #357 (line in Coconut source)
    def __eq__(self, other):  #357 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #357 (line in Coconut source)
    def __hash__(self):  #357 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #357 (line in Coconut source)
    if not TYPE_CHECKING:  #357 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #357 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #357 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #357 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #357 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #357 (line in Coconut source)

    @_coconut_tco  #363 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #363 (line in Coconut source)
        return _coconut_tail_call_of(mempty_as)(example)  #364 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> T.Any:  #366 (line in Coconut source)
        return other  #366 (line in Coconut source)


    def __repr__(self) -> str:  #368 (line in Coconut source)
        return "mempty"  #368 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #368 (line in Coconut source)

class Empty(_coconut.collections.namedtuple("Empty", ()), Polymorphic):  #371 (line in Coconut source)
    """
    empty before it knows what Alternative it's in;
    resolved using the __empty__ method (see asTypeOf)
    """  #375 (line in Coconut source)

    __slots__ = ()  #371 (line in Coconut source)
    _coconut_is_data = True  #371 (line in Coconut source)
    __match_args__ = ()  #371 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #371 (line in Coconut source)
    def __eq__(self, other):  #371 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #371 (line in Coconut source)
    def __hash__(self):  #371 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #371 (line in Coconut source)
    if not TYPE_CHECKING:  #371 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #371 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #371 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #371 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #371 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #371 (line in Coconut source)

    @_coconut_tco  #377 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #377 (line in Coconut source)
        return _coconut_tail_call_of(empty_as)(example)  #378 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #380 (line in Coconut source)
        return self  #380 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #382 (line in Coconut source)
        return self  #382 (line in Coconut source)


    def __alt__(self, other: T.Any) -> T.Any:  #384 (line in Coconut source)
        return other  #384 (line in Coconut source)


    def __repr__(self) -> str:  #386 (line in Coconut source)
        return "empty"  #386 (line in Coconut source)


#: mempty :: Monoid a => a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #386 (line in Coconut source)

mempty: T.Any = Mempty()  #390 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #390 (line in Coconut source)

#: empty :: Alternative f => f a
empty: T.Any = Empty()  #393 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #393 (line in Coconut source)


def pure(x: T.Any) -> T.Any:  #396 (line in Coconut source)
    """
    pure :: Applicative f => a -> f a
    -- pure is overridden by the __pure__ method;
    --  until it meets a value of a concrete Applicative,
    --  pure(x) is a placeholder that acts like any Applicative
    """  #402 (line in Coconut source)
    return Pure(x)  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure)  #396 (line in Coconut source)


return_ = pure  #406 (line in Coconut source)


def fail(msg: str) -> T.Any:  #409 (line in Coconut source)
    """
    fail :: MonadFail m => String -> m a
    -- fail is overridden by the __fail__ method
    """  #413 (line in Coconut source)
    return Fail(msg)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail)  #409 (line in Coconut source)


_RESOLUTION_LIMIT = 8  #417 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def _resolve(x: T.Any, y: T.Any, depth: int=0) -> T.Any:  #420 (line in Coconut source)
    while True:  #420 (line in Coconut source)
        if depth < _RESOLUTION_LIMIT and (isinstance)(x, Polymorphic) and not (isinstance)(y, Polymorphic):  #421 (line in Coconut source)
            try:  #422 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #422 (line in Coconut source)
            except _coconut.NameError:  #422 (line in Coconut source)
                _coconut_tre_check_0 = False  #422 (line in Coconut source)
            if _coconut_tre_check_0:  #422 (line in Coconut source)
                (x, y, depth,) = (x.resolve_as(y), y, depth + 1,)  #422 (line in Coconut source)
                continue  #422 (line in Coconut source)
            else:  #422 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.resolve_as(y), y, depth + 1)  #422 (line in Coconut source)

        if (isinstance)(x, Generalizable) and not (isinstance)(y, type(x)) and (defines)(y, "__lift__"):  #423 (line in Coconut source)
            try:  #424 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #424 (line in Coconut source)
            except _coconut.NameError:  #424 (line in Coconut source)
                _coconut_tre_check_0 = False  #424 (line in Coconut source)
            if _coconut_tre_check_0:  #424 (line in Coconut source)
                (x, y, depth,) = (x.generalize(), y, depth,)  #424 (line in Coconut source)
                continue  #424 (line in Coconut source)
            else:  #424 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.generalize(), y, depth)  #424 (line in Coconut source)

        return x  #425 (line in Coconut source)
        return None  #420 (line in Coconut source)


_coconut_recursive_func_0 = _resolve  #420 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve)  #420 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #428 (line in Coconut source)

@_coconut_tco  #428 (line in Coconut source)
def asTypeOf(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #428 (line in Coconut source)
    """
    asTypeOf :: a -> a -> a
    -- asTypeOf(x, y) is x, but with the placeholders pure(...), fail(...),
    --  mempty, and empty resolved to the type of y
    """  #433 (line in Coconut source)
    return _coconut_tail_call_of(_resolve)(x, y)  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTypeOf)  #428 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #437 (line in Coconut source)

def asActionOf(x: _coconut_typevar_A_2, example: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #437 (line in Coconut source)
    """asTypeOf, for running actions, where it's a mistake if x turns out to be something else."""  #438 (line in Coconut source)
    resolved = (asTypeOf)(x, example)  #439 (line in Coconut source)
    if (isinstance)(resolved, type(example)):  #440 (line in Coconut source)
        return resolved  #441 (line in Coconut source)
    hint = (  #442 (line in Coconut source)
        "an action of the monad inside a transformer needs lift or liftIO" if (defines)(resolved, "__bind__")  #443 (line in Coconut source)
        else (  #444 (line in Coconut source)
            "to make a plain value into an action, use pure(value); if it's the result of an await, await binds "  #445 (line in Coconut source)
            + "tighter than any operator, so put parentheses around all of the action, as in await (m `catch` f)"))  #446 (line in Coconut source)
    raise TypeError("expected an action of {_coconut_format_0}, but got {_coconut_format_1!r} ({_coconut_format_2})".format(_coconut_format_0=(type(example).__name__), _coconut_format_1=(resolved), _coconut_format_2=(hint)))  #449 (line in Coconut source)


# Functor:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asActionOf)  #437 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #455 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #455 (line in Coconut source)
class SupportsFmap(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #455 (line in Coconut source)
    """Anything with an __fmap__ method."""  #456 (line in Coconut source)
    def __fmap__(self, func: _coconut_typevar_F_0, /) -> _coconut_typevar_R_0:  #457 (line in Coconut source)
        return bot  #457 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #457 (line in Coconut source)

if TYPE_CHECKING:  #460 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #460 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #460 (line in Coconut source)
    _coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #460 (line in Coconut source)
    _coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #460 (line in Coconut source)
    @_coconut.typing.overload  #460 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    def fmap(func: _coconut_typevar_F_1, obj: SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #460 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #460 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #460 (line in Coconut source)
    @_coconut.typing.overload  #460 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #460 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #460 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #460 (line in Coconut source)
    @_coconut.typing.overload  #460 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Sequence[_coconut_typevar_A_3]) -> _coconut.typing.Sequence[_coconut_typevar_B_0]:  #460 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #460 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #460 (line in Coconut source)
    @_coconut.typing.overload  #460 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[str], str], obj: str) -> str:  #460 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #460 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #460 (line in Coconut source)
    @_coconut.typing.overload  #460 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: T.Tuple[_coconut_typevar_A_3, ...]) -> T.Tuple[_coconut_typevar_B_0, ...]:  #460 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #460 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #460 (line in Coconut source)
    @_coconut.typing.overload  #460 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #460 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #460 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #460 (line in Coconut source)
    @_coconut.typing.overload  #460 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Callable[..., _coconut_typevar_A_3]) -> _coconut.typing.Callable[..., _coconut_typevar_B_0]:  #460 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #460 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #460 (line in Coconut source)
    @_coconut.typing.overload  #460 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    def fmap(func: T.Any, obj: T.Any) -> T.Any:  #460 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #460 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #460 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    def fmap(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #460 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #460 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #460 (line in Coconut source)
else:  #460 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    @_coconut_match_params(('0 func, obj', '1 _coconut_match_arg_0, obj'))  #465 (line in Coconut source)
    def fmap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #460 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #460 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #460 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #460 (line in Coconut source)

        if TYPE_CHECKING:  #460 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #460 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #460 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #460 (line in Coconut source)
        if not _coconut_match_check_5:  #475 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #475 (line in Coconut source)
            if TYPE_CHECKING:  #475 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #475 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #475 (line in Coconut source)
                func = _coconut_sentinel  #475 (line in Coconut source)
                obj = _coconut_sentinel  #475 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #475 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #475 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #475 (line in Coconut source)
                if (declares)(_coconut_match_temp_42, "__fmap__"):  #475 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_41  #475 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_42  #475 (line in Coconut source)
                    if not _coconut_match_kwargs:  #475 (line in Coconut source)
                        _coconut_match_check_5 = True  #475 (line in Coconut source)
            if _coconut_match_check_5:  #475 (line in Coconut source)
                func = _coconut_match_set_name_func  #475 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #475 (line in Coconut source)

                return _coconut_tail_call_of(method(obj, "__fmap__"))(func)  #475 (line in Coconut source)

        if not _coconut_match_check_5:  #476 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #476 (line in Coconut source)
            if TYPE_CHECKING:  #476 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #476 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #476 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #476 (line in Coconut source)
                func = _coconut_sentinel  #476 (line in Coconut source)
                obj = _coconut_sentinel  #476 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #476 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #476 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #476 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_44):  #476 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_43  #476 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_44  #476 (line in Coconut source)
                    if not _coconut_match_kwargs:  #476 (line in Coconut source)
                        _coconut_match_check_5 = True  #476 (line in Coconut source)
            if _coconut_match_check_5:  #476 (line in Coconut source)
                func = _coconut_match_set_name_func  #476 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #476 (line in Coconut source)
                if not (defines)(obj, "__fmap__"):  #476 (line in Coconut source)
# (a String is a list of Chars, so this gives back a str only for Char results,
                    return _coconut_forward_compose(obj, func)  #476 (line in Coconut source)

#  where Coconut's fmap would join longer strs or raise on anything else)
                else:  #476 (line in Coconut source)
                    _coconut_match_check_5 = False  #476 (line in Coconut source)

        if not _coconut_match_check_5:  #479 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #479 (line in Coconut source)
            if TYPE_CHECKING:  #479 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #479 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #479 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #479 (line in Coconut source)
                func = _coconut_sentinel  #479 (line in Coconut source)
                obj = _coconut_sentinel  #479 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #479 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #479 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #479 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_46, (str, bytes, bytearray)):  #479 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_45  #479 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_46  #479 (line in Coconut source)
                    if not _coconut_match_kwargs:  #479 (line in Coconut source)
                        _coconut_match_check_5 = True  #479 (line in Coconut source)
            if _coconut_match_check_5:  #479 (line in Coconut source)
                func = _coconut_match_set_name_func  #479 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #479 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(obj, map(func, obj))  #479 (line in Coconut source)

        if not _coconut_match_check_5:  #480 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #480 (line in Coconut source)
            if TYPE_CHECKING:  #480 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #480 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #480 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_sentinel  #480 (line in Coconut source)
                obj = _coconut_sentinel  #480 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #480 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #480 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_47  #480 (line in Coconut source)
                if not _coconut_match_kwargs:  #480 (line in Coconut source)
                    _coconut_match_check_5 = True  #480 (line in Coconut source)
            if _coconut_match_check_5:  #480 (line in Coconut source)
                _coconut_match_check_5 = False  #480 (line in Coconut source)
                if not _coconut_match_check_5:  #480 (line in Coconut source)
                    if _coconut_match_temp_47 is None:  #480 (line in Coconut source)
                        _coconut_match_check_5 = True  #480 (line in Coconut source)
# (what a dict's keys(), values(), and items() give can't be made from anything else)
                if not _coconut_match_check_5:  #480 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_47, (int, float, complex)):  #480 (line in Coconut source)
                        _coconut_match_check_5 = True  #480 (line in Coconut source)


            if _coconut_match_check_5:  #480 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #480 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Functor", obj)  #480 (line in Coconut source)


        if not _coconut_match_check_5:  #482 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #482 (line in Coconut source)
            if TYPE_CHECKING:  #482 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #482 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #482 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #482 (line in Coconut source)
                func = _coconut_sentinel  #482 (line in Coconut source)
                obj = _coconut_sentinel  #482 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #482 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #482 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #482 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_49, _MappingView):  #482 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_48  #482 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_49  #482 (line in Coconut source)
                    if not _coconut_match_kwargs:  #482 (line in Coconut source)
                        _coconut_match_check_5 = True  #482 (line in Coconut source)
            if _coconut_match_check_5:  #482 (line in Coconut source)
                func = _coconut_match_set_name_func  #482 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #482 (line in Coconut source)
# (Coconut's fmap maps a Mapping's items and rebuilds it; Haskell's maps its values)
                return list(map(func, obj))  #482 (line in Coconut source)


        if not _coconut_match_check_5:  #484 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #484 (line in Coconut source)
            if TYPE_CHECKING:  #484 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #484 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #484 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #484 (line in Coconut source)
                func = _coconut_sentinel  #484 (line in Coconut source)
                obj = _coconut_sentinel  #484 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #484 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #484 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #484 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_51, _Mapping):  #484 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_50  #484 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_51  #484 (line in Coconut source)
                    if not _coconut_match_kwargs:  #484 (line in Coconut source)
                        _coconut_match_check_5 = True  #484 (line in Coconut source)
            if _coconut_match_check_5:  #484 (line in Coconut source)
                func = _coconut_match_set_name_func  #484 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #484 (line in Coconut source)
                if not (defines)(obj, "__fmap__"):  #484 (line in Coconut source)

                    if TYPE_CHECKING:  #485 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #485 (line in Coconut source)
                    else:  #485 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #485 (line in Coconut source)
                        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #485 (line in Coconut source)
                            _coconut_match_check_6 = False  #485 (line in Coconut source)
                            if TYPE_CHECKING:  #485 (line in Coconut source)
                                _coconut_match_set_name_k = _coconut_sentinel  #485 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_sentinel  #485 (line in Coconut source)
                                k = _coconut_sentinel  #485 (line in Coconut source)
                                v = _coconut_sentinel  #485 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #485 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #485 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #485 (line in Coconut source)
                                _coconut_match_temp_52 = _coconut_match_args[0]  #485 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_52) == 2):  #485 (line in Coconut source)
                                    _coconut_match_set_name_k = _coconut_match_temp_52[0]  #485 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_52[1]  #485 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #485 (line in Coconut source)
                                        _coconut_match_check_6 = True  #485 (line in Coconut source)
                            if _coconut_match_check_6:  #485 (line in Coconut source)
                                k = _coconut_match_set_name_k  #485 (line in Coconut source)
                                v = _coconut_match_set_name_v  #485 (line in Coconut source)
                            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #485 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, obj `isinstance` _Mapping if not obj `defines` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #485 (line in Coconut source)
                            if _coconut_match_check_6 is False:  #485 (line in Coconut source)
                                raise _coconut_FunctionMatchError('case(func, obj `isinstance` _Mapping if not obj `defines` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)', _coconut_match_args)  #485 (line in Coconut source)
                            return (k, func(v))  #485 (line in Coconut source)

                    return _coconut_tail_call_of(_builtin_fmap)((((lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), obj)  #484 (line in Coconut source)
                else:  #484 (line in Coconut source)
                    _coconut_match_check_5 = False  #484 (line in Coconut source)

        if not _coconut_match_check_5:  #485 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #485 (line in Coconut source)
            if TYPE_CHECKING:  #485 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #485 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #485 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #485 (line in Coconut source)
                func = _coconut_sentinel  #485 (line in Coconut source)
                obj = _coconut_sentinel  #485 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #485 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #485 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #485 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_53  #485 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_54  #485 (line in Coconut source)
                if not _coconut_match_kwargs:  #485 (line in Coconut source)
                    _coconut_match_check_5 = True  #485 (line in Coconut source)
            if _coconut_match_check_5:  #485 (line in Coconut source)
                func = _coconut_match_set_name_func  #485 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #485 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_fmap)(func, obj)  #485 (line in Coconut source)



        if _coconut_match_check_5 is False:  #460 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\fmap[A, B, R, F]:', _coconut_match_args)  #460 (line in Coconut source)




@_coconut_tco  #488 (line in Coconut source)
def fmapConst(x: T.Any, obj: T.Any) -> T.Any:  #488 (line in Coconut source)
    """
    fmapConst :: Functor f => a -> f b -> f a
    fmapConst = (<$)
    """  #492 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(x), obj)  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConst)  #488 (line in Coconut source)


@_coconut_tco  #496 (line in Coconut source)
def fmapFlipped(obj: T.Any, func: T.Any) -> T.Any:  #496 (line in Coconut source)
    """
    import Data.Functor
    fmapFlipped :: Functor f => f a -> (a -> b) -> f b
    fmapFlipped = (<&>)
    """  #501 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, obj)  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapFlipped)  #496 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def fmapConstFlipped(obj: T.Any, x: T.Any) -> T.Any:  #505 (line in Coconut source)
    """
    import Data.Functor
    fmapConstFlipped :: Functor f => f a -> b -> f b
    fmapConstFlipped = ($>)
    """  #510 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)(x, obj)  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConstFlipped)  #505 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def void(obj: T.Any) -> T.Any:  #514 (line in Coconut source)
    """
    import Data.Functor
    void :: Functor f => f a -> f ()
    """  #518 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)((), obj)  #519 (line in Coconut source)


# Applicative:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(void)  #514 (line in Coconut source)


@_coconut_tco  #525 (line in Coconut source)
def ap(fs: T.Any, xs: T.Any) -> T.Any:  #525 (line in Coconut source)
    """
    ap :: Applicative f => f (a -> b) -> f a -> f b
    ap = (<*>)
    -- ap is overridden by the __ap__ method;
    --  the default implementation uses bind and fmap
    """  #531 (line in Coconut source)
    if (isinstance)(fs, Generalizable) and (defines)(fs, "__ap__"):  #532 (line in Coconut source)
        return _coconut_tail_call_of(method(fs, "__ap__"))(xs)  #533 (line in Coconut source)
    if (isinstance)(fs, Generalizable) or (isinstance)(xs, Generalizable):  #534 (line in Coconut source)
# (a placeholder shouldn't resolve to these, since the result might be in a transformer)
        return _coconut_tail_call_of((bind))(fs, (lambda f: fmap(f, xs)))  #536 (line in Coconut source)
    resolved_fs = (asTypeOf)(fs, xs)  #537 (line in Coconut source)
    resolved_xs = (asTypeOf)(xs, resolved_fs)  #538 (line in Coconut source)
    if (defines)(resolved_fs, "__ap__"):  #539 (line in Coconut source)
        return _coconut_tail_call_of(method(resolved_fs, "__ap__"))(resolved_xs)  #540 (line in Coconut source)
    return _coconut_tail_call_of((bind))(resolved_fs, (lambda f: fmap(f, resolved_xs)))  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap)  #525 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #544 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #544 (line in Coconut source)

@_coconut_tco  #544 (line in Coconut source)
def liftA(func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_1], xs: T.Any) -> T.Any:  #544 (line in Coconut source)
    """
    liftA :: Applicative f => (a -> b) -> f a -> f b
    """  #547 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, xs)  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA)  #544 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #551 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #551 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #551 (line in Coconut source)

@_coconut_tco  #551 (line in Coconut source)
def liftA2(func: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_B_2], _coconut_typevar_C_0], xs: T.Any, ys: T.Any) -> T.Any:  #551 (line in Coconut source)
    """
    liftA2 :: Applicative f => (a -> b -> c) -> f a -> f b -> f c
    -- func should be a two-argument (uncurried) function
    """  #555 (line in Coconut source)
    return _coconut_tail_call_of((ap))(fmap(_coconut_partial(_coconut_partial, func), xs), ys)  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2)  #551 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #559 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #559 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #559 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #559 (line in Coconut source)

@_coconut_tco  #559 (line in Coconut source)
def liftA3(func: _coconut.typing.Callable[[_coconut_typevar_A_6, _coconut_typevar_B_3, _coconut_typevar_C_1], _coconut_typevar_D_0], xs: T.Any, ys: T.Any, zs: T.Any) -> T.Any:  #559 (line in Coconut source)
    """
    liftA3 :: Applicative f => (a -> b -> c -> d) -> f a -> f b -> f c -> f d
    """  #562 (line in Coconut source)
    return _coconut_tail_call_of((ap))((ap)(fmap(lambda x: lambda y: lambda z: func(x, y, z), xs), ys), zs)  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA3)  #559 (line in Coconut source)


@_coconut_tco  #566 (line in Coconut source)
def seqAr(xs: T.Any, ys: T.Any) -> T.Any:  #566 (line in Coconut source)
    """
    seqAr :: Applicative f => f a -> f b -> f b
    seqAr = (*>)
    """  #570 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda _, y: y, xs, ys)  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAr)  #566 (line in Coconut source)


@_coconut_tco  #574 (line in Coconut source)
def seqAl(xs: T.Any, ys: T.Any) -> T.Any:  #574 (line in Coconut source)
    """
    seqAl :: Applicative f => f a -> f b -> f a
    seqAl = (<*)
    """  #578 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda x, _: x, xs, ys)  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAl)  #574 (line in Coconut source)


@_coconut_tco  #582 (line in Coconut source)
def _apply_to(x: T.Any, f: T.Any) -> T.Any:  #582 (line in Coconut source)
    return _coconut_tail_call_of(f)(x)  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_to)  #582 (line in Coconut source)


@_coconut_tco  #585 (line in Coconut source)
def apFlipped(xs: T.Any, fs: T.Any) -> T.Any:  #585 (line in Coconut source)
    """
    apFlipped :: Applicative f => f a -> f (a -> b) -> f b
    apFlipped = (<**>)
    """  #589 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(_apply_to, xs, fs)  #590 (line in Coconut source)


# Monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apFlipped)  #585 (line in Coconut source)


_coconut_typevar_F_2 = _coconut.typing.TypeVar("_coconut_typevar_F_2", infer_variance=True)  #596 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #596 (line in Coconut source)
class SupportsBind(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_2, _coconut_typevar_R_2]):  #596 (line in Coconut source)
    """Anything with a __bind__ method."""  #597 (line in Coconut source)
    def __bind__(self, func: _coconut_typevar_F_2, /) -> _coconut_typevar_R_2:  #598 (line in Coconut source)
        return bot  #598 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #598 (line in Coconut source)

def _flat_items(m: T.Any, func: T.Any) -> T.Iterator[T.Any]:  #601 (line in Coconut source)
    return (y for x in m for y in (_foldable_items)(((asTypeOf)(func(x), m))))  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat_items)  #601 (line in Coconut source)


@_coconut_tco  #605 (line in Coconut source)
def _foldable_items(xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #605 (line in Coconut source)
    if (defines)(xs, "__toList__"):  #606 (line in Coconut source)
        return _coconut_tail_call_of(method(xs, "__toList__"))()  #606 (line in Coconut source)
    return xs  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldable_items)  #605 (line in Coconut source)


@_coconut_tco  #609 (line in Coconut source)
def _is_polymorphic_monad(m: T.Any) -> bool:  #609 (line in Coconut source)
    if TYPE_CHECKING:  #610 (line in Coconut source)
        return (isinstance)(m, Polymorphic) and (defines)(m, "__bind__")  #610 (line in Coconut source)
    else:  #610 (line in Coconut source)
        _coconut_tail_operand_2 = (isinstance)(m, Polymorphic)  #610 (line in Coconut source)
        if not _coconut_tail_operand_2:  #610 (line in Coconut source)
            return _coconut_tail_operand_2  #610 (line in Coconut source)
        return _coconut_tail_call_of((defines))(m, "__bind__")  #610 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_polymorphic_monad)  #609 (line in Coconut source)


if TYPE_CHECKING:  #613 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #613 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #613 (line in Coconut source)
    _coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #613 (line in Coconut source)
    _coconut_typevar_F_3 = _coconut.typing.TypeVar("_coconut_typevar_F_3", infer_variance=True)  #613 (line in Coconut source)
    @_coconut.typing.overload  #613 (line in Coconut source)
    @_coconut_tco  #613 (line in Coconut source)
    def bind(m: SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], func: _coconut_typevar_F_3) -> _coconut_typevar_R_3:  #613 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #613 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #613 (line in Coconut source)
    @_coconut.typing.overload  #613 (line in Coconut source)
    @_coconut_tco  #613 (line in Coconut source)
    def bind(m: _coconut.typing.Sequence[_coconut_typevar_A_7], func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut.typing.Sequence[_coconut_typevar_B_4]]) -> _coconut.typing.Sequence[_coconut_typevar_B_4]:  #613 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #613 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #613 (line in Coconut source)
    @_coconut.typing.overload  #613 (line in Coconut source)
    @_coconut_tco  #613 (line in Coconut source)
    def bind(m: T.Tuple[_coconut_typevar_A_7, ...], func: _coconut.typing.Callable[[_coconut_typevar_A_7], T.Tuple[_coconut_typevar_B_4, ...]]) -> T.Tuple[_coconut_typevar_B_4, ...]:  #613 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #613 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #613 (line in Coconut source)
    @_coconut.typing.overload  #613 (line in Coconut source)
    @_coconut_tco  #613 (line in Coconut source)
    def bind(m: T.Any, func: T.Any) -> T.Any:  #613 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #613 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #613 (line in Coconut source)
    @_coconut_tco  #613 (line in Coconut source)
    def bind(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #613 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #613 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #613 (line in Coconut source)
else:  #613 (line in Coconut source)
    @_coconut_tco  #613 (line in Coconut source)
    @_coconut_match_params('0 m, func')  #620 (line in Coconut source)
    def bind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #613 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #613 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #613 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #613 (line in Coconut source)

        if TYPE_CHECKING:  #613 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #613 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #613 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #613 (line in Coconut source)
        if not _coconut_match_check_7:  #625 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #625 (line in Coconut source)
            if TYPE_CHECKING:  #625 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #625 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #625 (line in Coconut source)
                m = _coconut_sentinel  #625 (line in Coconut source)
                func = _coconut_sentinel  #625 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #625 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #625 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #625 (line in Coconut source)
                if (_is_polymorphic_monad)(_coconut_match_temp_55):  #625 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_55  #625 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_56  #625 (line in Coconut source)
                    if not _coconut_match_kwargs:  #625 (line in Coconut source)
                        _coconut_match_check_7 = True  #625 (line in Coconut source)
            if _coconut_match_check_7:  #625 (line in Coconut source)
                m = _coconut_match_set_name_m  #625 (line in Coconut source)
                func = _coconut_match_set_name_func  #625 (line in Coconut source)
# (these resolve func's placeholders themselves, since func might return an
                return _coconut_tail_call_of(method(m, "__bind__"))(func)  #625 (line in Coconut source)

#  action of a monad transformer)

        if not _coconut_match_check_7:  #628 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #628 (line in Coconut source)
            if TYPE_CHECKING:  #628 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #628 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #628 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #628 (line in Coconut source)
                m = _coconut_sentinel  #628 (line in Coconut source)
                func = _coconut_sentinel  #628 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #628 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #628 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #628 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_57, Generalizable):  #628 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_57  #628 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_58  #628 (line in Coconut source)
                    if not _coconut_match_kwargs:  #628 (line in Coconut source)
                        _coconut_match_check_7 = True  #628 (line in Coconut source)
            if _coconut_match_check_7:  #628 (line in Coconut source)
                m = _coconut_match_set_name_m  #628 (line in Coconut source)
                func = _coconut_match_set_name_func  #628 (line in Coconut source)
# (the other cases resolve func's placeholders, like pure(x), against m)
                return _coconut_tail_call_of(m.__bind__)(func)  #628 (line in Coconut source)


        if not _coconut_match_check_7:  #630 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #630 (line in Coconut source)
            if TYPE_CHECKING:  #630 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #630 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #630 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #630 (line in Coconut source)
                m = _coconut_sentinel  #630 (line in Coconut source)
                func = _coconut_sentinel  #630 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #630 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #630 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #630 (line in Coconut source)
                if (defines)(_coconut_match_temp_59, "__bind__"):  #630 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_59  #630 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_60  #630 (line in Coconut source)
                    if not _coconut_match_kwargs:  #630 (line in Coconut source)
                        _coconut_match_check_7 = True  #630 (line in Coconut source)
            if _coconut_match_check_7:  #630 (line in Coconut source)
                m = _coconut_match_set_name_m  #630 (line in Coconut source)
                func = _coconut_match_set_name_func  #630 (line in Coconut source)

                return _coconut_tail_call_of(method(m, "__bind__"))(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)))  #630 (line in Coconut source)

        if not _coconut_match_check_7:  #631 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #631 (line in Coconut source)
            if TYPE_CHECKING:  #631 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #631 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #631 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #631 (line in Coconut source)
                m = _coconut_sentinel  #631 (line in Coconut source)
                func = _coconut_sentinel  #631 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #631 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #631 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #631 (line in Coconut source)
                if (defines)(_coconut_match_temp_61, "__join__"):  #631 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_61  #631 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_62  #631 (line in Coconut source)
                    if not _coconut_match_kwargs:  #631 (line in Coconut source)
                        _coconut_match_check_7 = True  #631 (line in Coconut source)
            if _coconut_match_check_7:  #631 (line in Coconut source)
                m = _coconut_match_set_name_m  #631 (line in Coconut source)
                func = _coconut_match_set_name_func  #631 (line in Coconut source)

                return _coconut_tail_call_of(method(fmap(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)), m), "__join__"))()  #631 (line in Coconut source)

        if not _coconut_match_check_7:  #632 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #632 (line in Coconut source)
            if TYPE_CHECKING:  #632 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #632 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #632 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #632 (line in Coconut source)
                m = _coconut_sentinel  #632 (line in Coconut source)
                func = _coconut_sentinel  #632 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #632 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #632 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #632 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_63):  #632 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_63  #632 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_64  #632 (line in Coconut source)
                    if not _coconut_match_kwargs:  #632 (line in Coconut source)
                        _coconut_match_check_7 = True  #632 (line in Coconut source)
            if _coconut_match_check_7:  #632 (line in Coconut source)
                m = _coconut_match_set_name_m  #632 (line in Coconut source)
                func = _coconut_match_set_name_func  #632 (line in Coconut source)

                return _coconut_tail_call_of(m.and_then)(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)))  #632 (line in Coconut source)

        if not _coconut_match_check_7:  #633 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #633 (line in Coconut source)
            if TYPE_CHECKING:  #633 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #633 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #633 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #633 (line in Coconut source)
                m = _coconut_sentinel  #633 (line in Coconut source)
                func = _coconut_sentinel  #633 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #633 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #633 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #633 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_65):  #633 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_65  #633 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_66  #633 (line in Coconut source)
                    if not _coconut_match_kwargs:  #633 (line in Coconut source)
                        _coconut_match_check_7 = True  #633 (line in Coconut source)
            if _coconut_match_check_7:  #633 (line in Coconut source)
                m = _coconut_match_set_name_m  #633 (line in Coconut source)
                func = _coconut_match_set_name_func  #633 (line in Coconut source)

                return lambda r: func(m(r))(r)  #633 (line in Coconut source)

        if not _coconut_match_check_7:  #634 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #634 (line in Coconut source)
            if TYPE_CHECKING:  #634 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #634 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #634 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #634 (line in Coconut source)
                m = _coconut_sentinel  #634 (line in Coconut source)
                func = _coconut_sentinel  #634 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #634 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #634 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #634 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_67, _Iterator):  #634 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_67  #634 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_68  #634 (line in Coconut source)
                    if not _coconut_match_kwargs:  #634 (line in Coconut source)
                        _coconut_match_check_7 = True  #634 (line in Coconut source)
            if _coconut_match_check_7:  #634 (line in Coconut source)
                m = _coconut_match_set_name_m  #634 (line in Coconut source)
                func = _coconut_match_set_name_func  #634 (line in Coconut source)

                return _coconut_tail_call_of(_flat_items)(m, func)  #634 (line in Coconut source)

        if not _coconut_match_check_7:  #635 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #635 (line in Coconut source)
            if TYPE_CHECKING:  #635 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #635 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #635 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #635 (line in Coconut source)
                m = _coconut_sentinel  #635 (line in Coconut source)
                func = _coconut_sentinel  #635 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #635 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #635 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #635 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_69, _Iterable):  #635 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_69  #635 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_70  #635 (line in Coconut source)
                    if not _coconut_match_kwargs:  #635 (line in Coconut source)
                        _coconut_match_check_7 = True  #635 (line in Coconut source)
            if _coconut_match_check_7:  #635 (line in Coconut source)
                m = _coconut_match_set_name_m  #635 (line in Coconut source)
                func = _coconut_match_set_name_func  #635 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(m, _flat_items(m, func))  #635 (line in Coconut source)

        if not _coconut_match_check_7:  #636 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #636 (line in Coconut source)
            if TYPE_CHECKING:  #636 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #636 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #636 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #636 (line in Coconut source)
                m = _coconut_sentinel  #636 (line in Coconut source)
                func = _coconut_sentinel  #636 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #636 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #636 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #636 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_71  #636 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_72  #636 (line in Coconut source)
                if not _coconut_match_kwargs:  #636 (line in Coconut source)
                    _coconut_match_check_7 = True  #636 (line in Coconut source)
            if _coconut_match_check_7:  #636 (line in Coconut source)
                m = _coconut_match_set_name_m  #636 (line in Coconut source)
                func = _coconut_match_set_name_func  #636 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Monad", m)  #636 (line in Coconut source)



        if _coconut_match_check_7 is False:  #613 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bind[A, B, R, F]:', _coconut_match_args)  #613 (line in Coconut source)




@_coconut_tco  #639 (line in Coconut source)
def bindFrom(func: T.Any, m: T.Any) -> T.Any:  #639 (line in Coconut source)
    """
    bindFrom :: Monad m => (a -> m b) -> m a -> m b
    bindFrom = (=<<)
    """  #643 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, func)  #644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindFrom)  #639 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #647 (line in Coconut source)

@_coconut_tco  #647 (line in Coconut source)
def seqM(m1: T.Any, m2: _coconut_typevar_M_0) -> _coconut_typevar_M_0:  #647 (line in Coconut source)
    """
    seqM :: Monad m => m a -> m b -> m b
    seqM = (>>)
    """  #651 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda _: m2))  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqM)  #647 (line in Coconut source)


@_coconut_tco  #655 (line in Coconut source)
def join(mm: T.Any) -> T.Any:  #655 (line in Coconut source)
    """
    join :: Monad m => m (m a) -> m a
    -- join is overridden by the __join__ method, if there is one,
    --  and is otherwise bind(mm, id)
    """  #660 (line in Coconut source)
    if (defines)(mm, "__join__") and not (defines)(mm, "__bind__"):  #661 (line in Coconut source)
        return _coconut_tail_call_of(method(mm, "__join__"))()  #661 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mm, ident)  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #655 (line in Coconut source)


def kleisli(f: T.Any, g: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #664 (line in Coconut source)
    """
    kleisli :: Monad m => (a -> m b) -> (b -> m c) -> a -> m c
    kleisli = (>=>)
    """  #668 (line in Coconut source)
    return lambda *args, **kwargs: (bind)(f(*args, **kwargs), g)  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisli)  #664 (line in Coconut source)


@_coconut_tco  #672 (line in Coconut source)
def kleisliFrom(g: T.Any, f: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #672 (line in Coconut source)
    """
    kleisliFrom :: Monad m => (b -> m c) -> (a -> m b) -> a -> m c
    kleisliFrom = (<=<)
    """  #676 (line in Coconut source)
    return _coconut_tail_call_of(kleisli)(f, g)  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisliFrom)  #672 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #680 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #680 (line in Coconut source)

@_coconut_tco  #680 (line in Coconut source)
def liftM(func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_B_5], m: T.Any) -> T.Any:  #680 (line in Coconut source)
    """
    liftM :: Monad m => (a1 -> r) -> m a1 -> m r
    """  #683 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda x: pure(func(x))))  #684 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM)  #680 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #687 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #687 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #687 (line in Coconut source)

@_coconut_tco  #687 (line in Coconut source)
def liftM2(func: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_B_6], _coconut_typevar_C_2], m1: T.Any, m2: T.Any) -> T.Any:  #687 (line in Coconut source)
    """
    liftM2 :: Monad m => (a1 -> a2 -> r) -> m a1 -> m a2 -> m r
    """  #690 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda x: (bind)(m2, (lambda y: pure(func(x, y))))))  #691 (line in Coconut source)


# Semigroup and Monoid:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM2)  #687 (line in Coconut source)


if TYPE_CHECKING:  #697 (line in Coconut source)
    @_coconut_tco  #697 (line in Coconut source)
    def _mappend(x: T.Any, y: T.Any) -> T.Any:  #697 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #697 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #697 (line in Coconut source)
else:  #697 (line in Coconut source)
    @_coconut_tco  #697 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #698 (line in Coconut source)
    def _mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #697 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #697 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #697 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #697 (line in Coconut source)

        if TYPE_CHECKING:  #697 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #697 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #697 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #697 (line in Coconut source)
        if not _coconut_match_check_8:  #700 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #700 (line in Coconut source)
            if TYPE_CHECKING:  #700 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #700 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #700 (line in Coconut source)
                x = _coconut_sentinel  #700 (line in Coconut source)
                y = _coconut_sentinel  #700 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #700 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #700 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #700 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_73  #700 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_74  #700 (line in Coconut source)
                if not _coconut_match_kwargs:  #700 (line in Coconut source)
                    _coconut_match_check_8 = True  #700 (line in Coconut source)
            if _coconut_match_check_8:  #700 (line in Coconut source)
                x = _coconut_match_set_name_x  #700 (line in Coconut source)
                y = _coconut_match_set_name_y  #700 (line in Coconut source)
                if (defines)(x, "__mappend__"):  #700 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__mappend__"))(y)  #700 (line in Coconut source)
                else:  #700 (line in Coconut source)
                    _coconut_match_check_8 = False  #700 (line in Coconut source)

        if not _coconut_match_check_8:  #701 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #701 (line in Coconut source)
            if TYPE_CHECKING:  #701 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #701 (line in Coconut source)
            if _coconut_match_args_len == 2:  #701 (line in Coconut source)
                if _coconut_match_args[0] is None:  #701 (line in Coconut source)
                    if not _coconut_match_kwargs:  #701 (line in Coconut source)
                        _coconut_match_check_8 = True  #701 (line in Coconut source)
            if _coconut_match_check_8:  #701 (line in Coconut source)

                return None  #701 (line in Coconut source)

        if not _coconut_match_check_8:  #702 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #702 (line in Coconut source)
            if TYPE_CHECKING:  #702 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #702 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #702 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #702 (line in Coconut source)
                x = _coconut_sentinel  #702 (line in Coconut source)
                y = _coconut_sentinel  #702 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #702 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #702 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #702 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_75):  #702 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_75  #702 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_76  #702 (line in Coconut source)
                    if not _coconut_match_kwargs:  #702 (line in Coconut source)
                        _coconut_match_check_8 = True  #702 (line in Coconut source)
            if _coconut_match_check_8:  #702 (line in Coconut source)
                x = _coconut_match_set_name_x  #702 (line in Coconut source)
                y = _coconut_match_set_name_y  #702 (line in Coconut source)
                if len(x) == len(y):  #702 (line in Coconut source)

                    return tuple((mappend(a, b) for a, b in zip(x, y)))  #702 (line in Coconut source)
                else:  #702 (line in Coconut source)
                    _coconut_match_check_8 = False  #702 (line in Coconut source)

        if not _coconut_match_check_8:  #703 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #703 (line in Coconut source)
            if TYPE_CHECKING:  #703 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #703 (line in Coconut source)
            if _coconut_match_args_len == 2:  #703 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_args[0]):  #703 (line in Coconut source)
                    if not _coconut_match_kwargs:  #703 (line in Coconut source)
                        _coconut_match_check_8 = True  #703 (line in Coconut source)
            if _coconut_match_check_8:  #703 (line in Coconut source)

                raise TypeError("mappend: tuples must have the same length")  #704 (line in Coconut source)

        if not _coconut_match_check_8:  #705 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #705 (line in Coconut source)
            if TYPE_CHECKING:  #705 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #705 (line in Coconut source)
            if _coconut_match_args_len == 2:  #705 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (bool, int, float, complex)):  #705 (line in Coconut source)
                    if not _coconut_match_kwargs:  #705 (line in Coconut source)
                        _coconut_match_check_8 = True  #705 (line in Coconut source)
            if _coconut_match_check_8:  #705 (line in Coconut source)

                raise TypeError(  #706 (line in Coconut source)
                    "numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #707 (line in Coconut source)

        if not _coconut_match_check_8:  #709 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #709 (line in Coconut source)
            if TYPE_CHECKING:  #709 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #709 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #709 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #709 (line in Coconut source)
                x = _coconut_sentinel  #709 (line in Coconut source)
                y = _coconut_sentinel  #709 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #709 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #709 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #709 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_77, (str, bytes, list)):  #709 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_77  #709 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_78  #709 (line in Coconut source)
                    if not _coconut_match_kwargs:  #709 (line in Coconut source)
                        _coconut_match_check_8 = True  #709 (line in Coconut source)
            if _coconut_match_check_8:  #709 (line in Coconut source)
                x = _coconut_match_set_name_x  #709 (line in Coconut source)
                y = _coconut_match_set_name_y  #709 (line in Coconut source)

                return x + y  #709 (line in Coconut source)

        if not _coconut_match_check_8:  #710 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #710 (line in Coconut source)
            if TYPE_CHECKING:  #710 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #710 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #710 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #710 (line in Coconut source)
                x = _coconut_sentinel  #710 (line in Coconut source)
                y = _coconut_sentinel  #710 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #710 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #710 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #710 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_79, (set, frozenset)):  #710 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_79  #710 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_80  #710 (line in Coconut source)
                    if not _coconut_match_kwargs:  #710 (line in Coconut source)
                        _coconut_match_check_8 = True  #710 (line in Coconut source)
            if _coconut_match_check_8:  #710 (line in Coconut source)
                x = _coconut_match_set_name_x  #710 (line in Coconut source)
                y = _coconut_match_set_name_y  #710 (line in Coconut source)

                return x | y  #710 (line in Coconut source)

        if not _coconut_match_check_8:  #711 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #711 (line in Coconut source)
            if TYPE_CHECKING:  #711 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #711 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #711 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #711 (line in Coconut source)
                x = _coconut_sentinel  #711 (line in Coconut source)
                y = _coconut_sentinel  #711 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #711 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #711 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #711 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_81, _Mapping):  #711 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_81  #711 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_82  #711 (line in Coconut source)
                    if not _coconut_match_kwargs:  #711 (line in Coconut source)
                        _coconut_match_check_8 = True  #711 (line in Coconut source)
            if _coconut_match_check_8:  #711 (line in Coconut source)
                x = _coconut_match_set_name_x  #711 (line in Coconut source)
                y = _coconut_match_set_name_y  #711 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, (flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: y.items(), lambda: x.items()))))  #711 (line in Coconut source)

        if not _coconut_match_check_8:  #712 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #712 (line in Coconut source)
            if TYPE_CHECKING:  #712 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #712 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #712 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #712 (line in Coconut source)
                f = _coconut_sentinel  #712 (line in Coconut source)
                g = _coconut_sentinel  #712 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #712 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #712 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #712 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_83):  #712 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_83  #712 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_84  #712 (line in Coconut source)
                    if not _coconut_match_kwargs:  #712 (line in Coconut source)
                        _coconut_match_check_8 = True  #712 (line in Coconut source)
            if _coconut_match_check_8:  #712 (line in Coconut source)
                f = _coconut_match_set_name_f  #712 (line in Coconut source)
                g = _coconut_match_set_name_g  #712 (line in Coconut source)

                return lambda *args, **kwargs: mappend(f(*args, **kwargs), g(*args, **kwargs))  #712 (line in Coconut source)

        if not _coconut_match_check_8:  #713 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #713 (line in Coconut source)
            if TYPE_CHECKING:  #713 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #713 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #713 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #713 (line in Coconut source)
                x = _coconut_sentinel  #713 (line in Coconut source)
                y = _coconut_sentinel  #713 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #713 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #713 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #713 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_85, _Iterator):  #713 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_85  #713 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_86  #713 (line in Coconut source)
                    if not _coconut_match_kwargs:  #713 (line in Coconut source)
                        _coconut_match_check_8 = True  #713 (line in Coconut source)
            if _coconut_match_check_8:  #713 (line in Coconut source)
                x = _coconut_match_set_name_x  #713 (line in Coconut source)
                y = _coconut_match_set_name_y  #713 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #713 (line in Coconut source)

        if not _coconut_match_check_8:  #714 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #714 (line in Coconut source)
            if TYPE_CHECKING:  #714 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #714 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #714 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #714 (line in Coconut source)
                x = _coconut_sentinel  #714 (line in Coconut source)
                y = _coconut_sentinel  #714 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #714 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #714 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #714 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_87, _Iterable):  #714 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_87  #714 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_88  #714 (line in Coconut source)
                    if not _coconut_match_kwargs:  #714 (line in Coconut source)
                        _coconut_match_check_8 = True  #714 (line in Coconut source)
            if _coconut_match_check_8:  #714 (line in Coconut source)
                x = _coconut_match_set_name_x  #714 (line in Coconut source)
                y = _coconut_match_set_name_y  #714 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #714 (line in Coconut source)

        if not _coconut_match_check_8:  #715 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #715 (line in Coconut source)
            if TYPE_CHECKING:  #715 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #715 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #715 (line in Coconut source)
                x = _coconut_sentinel  #715 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #715 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #715 (line in Coconut source)
                if not _coconut_match_kwargs:  #715 (line in Coconut source)
                    _coconut_match_check_8 = True  #715 (line in Coconut source)
            if _coconut_match_check_8:  #715 (line in Coconut source)
                x = _coconut_match_set_name_x  #715 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Semigroup", x)  #715 (line in Coconut source)



        if _coconut_match_check_8 is False:  #697 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mappend:', _coconut_match_args)  #697 (line in Coconut source)




if TYPE_CHECKING:  #718 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #718 (line in Coconut source)
    def mappend(x: _coconut_typevar_A_10, y: _coconut_typevar_A_10) -> _coconut_typevar_A_10:  #718 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #718 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #718 (line in Coconut source)
else:  #718 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #718 (line in Coconut source)
    def mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #718 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #718 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #718 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #718 (line in Coconut source)

        if TYPE_CHECKING:  #718 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #718 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #718 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #718 (line in Coconut source)
        if not _coconut_match_check_9:  #728 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #728 (line in Coconut source)
            if TYPE_CHECKING:  #728 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #728 (line in Coconut source)
                y = _coconut_sentinel  #728 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #728 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[0]  #728 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #728 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_89, Mempty):  #728 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_data_fields(_coconut_match_temp_89, Mempty, 'Mempty', 0)  #728 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_90  #728 (line in Coconut source)
                    if _coconut_match_temp_91 is not None:  #728 (line in Coconut source)
                        if not _coconut_match_kwargs:  #728 (line in Coconut source)
                            _coconut_match_check_9 = True  #728 (line in Coconut source)
            if _coconut_match_check_9:  #728 (line in Coconut source)
                y = _coconut_match_set_name_y  #728 (line in Coconut source)

                return y  #728 (line in Coconut source)

        if not _coconut_match_check_9:  #729 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #729 (line in Coconut source)
            if TYPE_CHECKING:  #729 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #729 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #729 (line in Coconut source)
                x = _coconut_sentinel  #729 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #729 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #729 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[1]  #729 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_92, Mempty):  #729 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_data_fields(_coconut_match_temp_92, Mempty, 'Mempty', 0)  #729 (line in Coconut source)
                    if _coconut_match_temp_93 is not None:  #729 (line in Coconut source)
                        if not _coconut_match_kwargs:  #729 (line in Coconut source)
                            _coconut_match_check_9 = True  #729 (line in Coconut source)
            if _coconut_match_check_9:  #729 (line in Coconut source)
                x = _coconut_match_set_name_x  #729 (line in Coconut source)

                return x  #729 (line in Coconut source)

        if not _coconut_match_check_9:  #730 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #730 (line in Coconut source)
            if TYPE_CHECKING:  #730 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #730 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #730 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #730 (line in Coconut source)
                x = _coconut_sentinel  #730 (line in Coconut source)
                y = _coconut_sentinel  #730 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #730 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #730 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #730 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_94  #730 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_95  #730 (line in Coconut source)
                if not _coconut_match_kwargs:  #730 (line in Coconut source)
                    _coconut_match_check_9 = True  #730 (line in Coconut source)
            if _coconut_match_check_9:  #730 (line in Coconut source)
                x = _coconut_match_set_name_x  #730 (line in Coconut source)
                y = _coconut_match_set_name_y  #730 (line in Coconut source)

                return (lambda rx: _mappend(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #730 (line in Coconut source)



        if _coconut_match_check_9 is False:  #718 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mappend[A]:', _coconut_match_args)  #718 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #733 (line in Coconut source)

def mconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #733 (line in Coconut source)
    """
    mconcat :: Monoid a => [a] -> a
    """  #736 (line in Coconut source)
    return (reduce)(lambda acc, x: mappend(x, acc), reversed(tuple(xs)), mempty)  #737 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #733 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #740 (line in Coconut source)

def sconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> _coconut_typevar_A_12:  #740 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #743 (line in Coconut source)
    return reduce(mappend, xs)  #744 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #740 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #747 (line in Coconut source)

@_coconut_tco  #747 (line in Coconut source)
def stimes(n: int, x: _coconut_typevar_A_13) -> _coconut_typevar_A_13:  #747 (line in Coconut source)
    """
    stimes :: (Integral b, Semigroup a) => b -> a -> a
    """  #750 (line in Coconut source)
    if n <= 0:  #751 (line in Coconut source)
        raise ValueError("stimes: positive multiplier expected")  #752 (line in Coconut source)
    return _coconut_tail_call_of((sconcat))((x,) * n)  #753 (line in Coconut source)


# Alternative and MonadPlus:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimes)  #747 (line in Coconut source)


if TYPE_CHECKING:  #759 (line in Coconut source)
    @_coconut_tco  #759 (line in Coconut source)
    def _alt(x: T.Any, y: T.Any) -> T.Any:  #759 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #759 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #759 (line in Coconut source)
else:  #759 (line in Coconut source)
    @_coconut_tco  #759 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #760 (line in Coconut source)
    def _alt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #759 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #759 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #759 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #759 (line in Coconut source)

        if TYPE_CHECKING:  #759 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #759 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #759 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #759 (line in Coconut source)
        if not _coconut_match_check_10:  #762 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #762 (line in Coconut source)
            if TYPE_CHECKING:  #762 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #762 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #762 (line in Coconut source)
                x = _coconut_sentinel  #762 (line in Coconut source)
                y = _coconut_sentinel  #762 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #762 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #762 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #762 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_96  #762 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_97  #762 (line in Coconut source)
                if not _coconut_match_kwargs:  #762 (line in Coconut source)
                    _coconut_match_check_10 = True  #762 (line in Coconut source)
            if _coconut_match_check_10:  #762 (line in Coconut source)
                x = _coconut_match_set_name_x  #762 (line in Coconut source)
                y = _coconut_match_set_name_y  #762 (line in Coconut source)
                if (defines)(x, "__alt__"):  #762 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__alt__"))(y)  #762 (line in Coconut source)
                else:  #762 (line in Coconut source)
                    _coconut_match_check_10 = False  #762 (line in Coconut source)

        if not _coconut_match_check_10:  #763 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #763 (line in Coconut source)
            if TYPE_CHECKING:  #763 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #763 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #763 (line in Coconut source)
                y = _coconut_sentinel  #763 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #763 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (Fail, Empty)):  #763 (line in Coconut source)
                    _coconut_match_temp_98 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #763 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_98  #763 (line in Coconut source)
                    if not _coconut_match_kwargs:  #763 (line in Coconut source)
                        _coconut_match_check_10 = True  #763 (line in Coconut source)
            if _coconut_match_check_10:  #763 (line in Coconut source)
                y = _coconut_match_set_name_y  #763 (line in Coconut source)
# a monad transformer that has no instance of its own uses the inner monad's
                return y  #763 (line in Coconut source)


        if not _coconut_match_check_10:  #765 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #765 (line in Coconut source)
            if TYPE_CHECKING:  #765 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #765 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #765 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #765 (line in Coconut source)
                x = _coconut_sentinel  #765 (line in Coconut source)
                y = _coconut_sentinel  #765 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #765 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #765 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #765 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_99  #765 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_100  #765 (line in Coconut source)
                if not _coconut_match_kwargs:  #765 (line in Coconut source)
                    _coconut_match_check_10 = True  #765 (line in Coconut source)
            if _coconut_match_check_10:  #765 (line in Coconut source)
                x = _coconut_match_set_name_x  #765 (line in Coconut source)
                y = _coconut_match_set_name_y  #765 (line in Coconut source)
                if (defines)(x, "__controlT__"):  #765 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__controlT__"))(lambda run: (alt)(run(x), run(y)))  #765 (line in Coconut source)
                else:  #765 (line in Coconut source)
                    _coconut_match_check_10 = False  #765 (line in Coconut source)

        if not _coconut_match_check_10:  #766 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #766 (line in Coconut source)
            if TYPE_CHECKING:  #766 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #766 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #766 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #766 (line in Coconut source)
                x = _coconut_sentinel  #766 (line in Coconut source)
                y = _coconut_sentinel  #766 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #766 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #766 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #766 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_101, Polymorphic):  #766 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_101  #766 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_102  #766 (line in Coconut source)
                    if not _coconut_match_kwargs:  #766 (line in Coconut source)
                        _coconut_match_check_10 = True  #766 (line in Coconut source)
            if _coconut_match_check_10:  #766 (line in Coconut source)
                x = _coconut_match_set_name_x  #766 (line in Coconut source)
                y = _coconut_match_set_name_y  #766 (line in Coconut source)

                return ByType("<|>", lambda example: alt((asTypeOf)(x, example), (asTypeOf)(y, example)))  #766 (line in Coconut source)

        if not _coconut_match_check_10:  #767 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #767 (line in Coconut source)
            if TYPE_CHECKING:  #767 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #767 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #767 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #767 (line in Coconut source)
                x = _coconut_sentinel  #767 (line in Coconut source)
                y = _coconut_sentinel  #767 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #767 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #767 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #767 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_103, (str, bytes, list, tuple)):  #767 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_103  #767 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_104  #767 (line in Coconut source)
                    if not _coconut_match_kwargs:  #767 (line in Coconut source)
                        _coconut_match_check_10 = True  #767 (line in Coconut source)
            if _coconut_match_check_10:  #767 (line in Coconut source)
                x = _coconut_match_set_name_x  #767 (line in Coconut source)
                y = _coconut_match_set_name_y  #767 (line in Coconut source)

                return x + y  #767 (line in Coconut source)

        if not _coconut_match_check_10:  #768 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #768 (line in Coconut source)
            if TYPE_CHECKING:  #768 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #768 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #768 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #768 (line in Coconut source)
                x = _coconut_sentinel  #768 (line in Coconut source)
                y = _coconut_sentinel  #768 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #768 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #768 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #768 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_105, _Iterator):  #768 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_105  #768 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_106  #768 (line in Coconut source)
                    if not _coconut_match_kwargs:  #768 (line in Coconut source)
                        _coconut_match_check_10 = True  #768 (line in Coconut source)
            if _coconut_match_check_10:  #768 (line in Coconut source)
                x = _coconut_match_set_name_x  #768 (line in Coconut source)
                y = _coconut_match_set_name_y  #768 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #768 (line in Coconut source)

        if not _coconut_match_check_10:  #769 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #769 (line in Coconut source)
            if TYPE_CHECKING:  #769 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #769 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #769 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #769 (line in Coconut source)
                x = _coconut_sentinel  #769 (line in Coconut source)
                y = _coconut_sentinel  #769 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #769 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #769 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #769 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_107, _Iterable):  #769 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_107  #769 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_108  #769 (line in Coconut source)
                    if not _coconut_match_kwargs:  #769 (line in Coconut source)
                        _coconut_match_check_10 = True  #769 (line in Coconut source)
            if _coconut_match_check_10:  #769 (line in Coconut source)
                x = _coconut_match_set_name_x  #769 (line in Coconut source)
                y = _coconut_match_set_name_y  #769 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #769 (line in Coconut source)

        if not _coconut_match_check_10:  #770 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #770 (line in Coconut source)
            if TYPE_CHECKING:  #770 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #770 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #770 (line in Coconut source)
                x = _coconut_sentinel  #770 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #770 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #770 (line in Coconut source)
                if not _coconut_match_kwargs:  #770 (line in Coconut source)
                    _coconut_match_check_10 = True  #770 (line in Coconut source)
            if _coconut_match_check_10:  #770 (line in Coconut source)
                x = _coconut_match_set_name_x  #770 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Alternative", x)  #770 (line in Coconut source)



        if _coconut_match_check_10 is False:  #759 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alt:', _coconut_match_args)  #759 (line in Coconut source)




if TYPE_CHECKING:  #773 (line in Coconut source)
    @_coconut_tco  #773 (line in Coconut source)
    def alt(x: T.Any, y: T.Any) -> T.Any:  #773 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #773 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #773 (line in Coconut source)
else:  #773 (line in Coconut source)
    @_coconut_tco  #773 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #779 (line in Coconut source)
    def alt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #773 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #773 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #773 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #773 (line in Coconut source)
        while True:  #773 (line in Coconut source)

            _coconut_match_check_11 = False  # type: _coconut.bool  #773 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #773 (line in Coconut source)

            if TYPE_CHECKING:  #773 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #773 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #773 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #773 (line in Coconut source)
            if not _coconut_match_check_11:  #781 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #781 (line in Coconut source)
                if TYPE_CHECKING:  #781 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #781 (line in Coconut source)
                    y = _coconut_sentinel  #781 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #781 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_args[0]  #781 (line in Coconut source)
                    _coconut_match_temp_110 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #781 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_109, Empty):  #781 (line in Coconut source)
                        _coconut_match_temp_111 = _coconut_match_data_fields(_coconut_match_temp_109, Empty, 'Empty', 0)  #781 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_110  #781 (line in Coconut source)
                        if _coconut_match_temp_111 is not None:  #781 (line in Coconut source)
                            if not _coconut_match_kwargs:  #781 (line in Coconut source)
                                _coconut_match_check_11 = True  #781 (line in Coconut source)
                if _coconut_match_check_11:  #781 (line in Coconut source)
                    y = _coconut_match_set_name_y  #781 (line in Coconut source)

                    return y  #781 (line in Coconut source)

            if not _coconut_match_check_11:  #782 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #782 (line in Coconut source)
                if TYPE_CHECKING:  #782 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #782 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #782 (line in Coconut source)
                    x = _coconut_sentinel  #782 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #782 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #782 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_match_args[1]  #782 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_112, Empty):  #782 (line in Coconut source)
                        _coconut_match_temp_113 = _coconut_match_data_fields(_coconut_match_temp_112, Empty, 'Empty', 0)  #782 (line in Coconut source)
                        if _coconut_match_temp_113 is not None:  #782 (line in Coconut source)
                            if not _coconut_match_kwargs:  #782 (line in Coconut source)
                                _coconut_match_check_11 = True  #782 (line in Coconut source)
                if _coconut_match_check_11:  #782 (line in Coconut source)
                    x = _coconut_match_set_name_x  #782 (line in Coconut source)

                    return x  #782 (line in Coconut source)

            if not _coconut_match_check_11:  #783 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #783 (line in Coconut source)
                if TYPE_CHECKING:  #783 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #783 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #783 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #783 (line in Coconut source)
                    x = _coconut_sentinel  #783 (line in Coconut source)
                    y = _coconut_sentinel  #783 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #783 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #783 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #783 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_114, Generalizable):  #783 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_114  #783 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_115  #783 (line in Coconut source)
                        if not _coconut_match_kwargs:  #783 (line in Coconut source)
                            _coconut_match_check_11 = True  #783 (line in Coconut source)
                if _coconut_match_check_11:  #783 (line in Coconut source)
                    x = _coconut_match_set_name_x  #783 (line in Coconut source)
                    y = _coconut_match_set_name_y  #783 (line in Coconut source)
                    if (defines)(x, "__alt__"):  #783 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__alt__"))(y)  #783 (line in Coconut source)
                    else:  #783 (line in Coconut source)
                        _coconut_match_check_11 = False  #783 (line in Coconut source)

            if not _coconut_match_check_11:  #784 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #784 (line in Coconut source)
                if TYPE_CHECKING:  #784 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #784 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #784 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #784 (line in Coconut source)
                    x = _coconut_sentinel  #784 (line in Coconut source)
                    y = _coconut_sentinel  #784 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #784 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #784 (line in Coconut source)
                    _coconut_match_temp_117 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #784 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_116, Generalizable):  #784 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_116  #784 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_117  #784 (line in Coconut source)
                        if not _coconut_match_kwargs:  #784 (line in Coconut source)
                            _coconut_match_check_11 = True  #784 (line in Coconut source)
                if _coconut_match_check_11:  #784 (line in Coconut source)
                    x = _coconut_match_set_name_x  #784 (line in Coconut source)
                    y = _coconut_match_set_name_y  #784 (line in Coconut source)

                    try:  #784 (line in Coconut source)
                        _coconut_tre_check_0 = alt is _coconut_recursive_func_1  #784 (line in Coconut source)
                    except _coconut.NameError:  #784 (line in Coconut source)
                        _coconut_tre_check_0 = False  #784 (line in Coconut source)
                    if _coconut_tre_check_0:  #784 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.generalize(), y)  #784 (line in Coconut source)
                        continue  #784 (line in Coconut source)
                    else:  #784 (line in Coconut source)
                        return _coconut_tail_call_of(alt)(x.generalize(), y)  #784 (line in Coconut source)


            if not _coconut_match_check_11:  #785 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #785 (line in Coconut source)
                if TYPE_CHECKING:  #785 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #785 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #785 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #785 (line in Coconut source)
                    x = _coconut_sentinel  #785 (line in Coconut source)
                    y = _coconut_sentinel  #785 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #785 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #785 (line in Coconut source)
                    _coconut_match_temp_119 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #785 (line in Coconut source)
                    if ((isinstance)(  #785 (line in Coconut source)
                        _coconut_match_temp_118, Polymorphic)) and ((isinstance)(_coconut_match_temp_119, Generalizable)):  #786 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_118  #785 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_119  #785 (line in Coconut source)
                        if not _coconut_match_kwargs:  #785 (line in Coconut source)
                            _coconut_match_check_11 = True  #785 (line in Coconut source)
                if _coconut_match_check_11:  #785 (line in Coconut source)
                    x = _coconut_match_set_name_x  #785 (line in Coconut source)
                    y = _coconut_match_set_name_y  #785 (line in Coconut source)
                    if not ((defines)(y, "__alt__") and (isinstance)(x, (Pure, Fail))):  #787 (line in Coconut source)

                        try:  #788 (line in Coconut source)
                            _coconut_tre_check_0 = alt is _coconut_recursive_func_1  #788 (line in Coconut source)
                        except _coconut.NameError:  #788 (line in Coconut source)
                            _coconut_tre_check_0 = False  #788 (line in Coconut source)
                        if _coconut_tre_check_0:  #788 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x,  #785 (line in Coconut source)
                                y.generalize())  #788 (line in Coconut source)
                            continue  #785 (line in Coconut source)
                        else:  #788 (line in Coconut source)
                            return _coconut_tail_call_of(alt)(x, y.generalize())  #788 (line in Coconut source)

                    else:  #787 (line in Coconut source)
                        _coconut_match_check_11 = False  #785 (line in Coconut source)

            if not _coconut_match_check_11:  #789 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #789 (line in Coconut source)
                if TYPE_CHECKING:  #789 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #789 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #789 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #789 (line in Coconut source)
                    x = _coconut_sentinel  #789 (line in Coconut source)
                    y = _coconut_sentinel  #789 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #789 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #789 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #789 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_120  #789 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_121  #789 (line in Coconut source)
                    if not _coconut_match_kwargs:  #789 (line in Coconut source)
                        _coconut_match_check_11 = True  #789 (line in Coconut source)
                if _coconut_match_check_11:  #789 (line in Coconut source)
                    x = _coconut_match_set_name_x  #789 (line in Coconut source)
                    y = _coconut_match_set_name_y  #789 (line in Coconut source)

                    return (lambda rx: _alt(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #789 (line in Coconut source)



            if _coconut_match_check_11 is False:  #773 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def alt:', _coconut_match_args)  #773 (line in Coconut source)
            return None  #773 (line in Coconut source)

    _coconut_recursive_func_1 = alt  #773 (line in Coconut source)



mplus = alt  #792 (line in Coconut source)

#: mzero :: MonadPlus m => m a
mzero: T.Any = empty  #795 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #795 (line in Coconut source)


@_coconut_tco  #798 (line in Coconut source)
def guard(cond: bool) -> T.Any:  #798 (line in Coconut source)
    """
    guard :: Alternative f => Bool -> f ()
    """  #801 (line in Coconut source)
    if cond:  #802 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #802 (line in Coconut source)
    return empty  #802 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guard)  #798 (line in Coconut source)


@_coconut_tco  #805 (line in Coconut source)
def optional(xs: T.Any) -> T.Any:  #805 (line in Coconut source)
    """
    import Control.Applicative
    optional :: Alternative f => f a -> f (Maybe a)
    """  #809 (line in Coconut source)
    from prelude.base.types import Just  #810 (line in Coconut source)
    from prelude.base.types import nothing  #810 (line in Coconut source)
    return _coconut_tail_call_of((alt))(fmap(Just, xs), pure(nothing))  #811 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #805 (line in Coconut source)


__all__ = [  #814 (line in Coconut source)
    "bot",  #815 (line in Coconut source)
    "Monadic",  #816 (line in Coconut source)
    "Polymorphic",  #817 (line in Coconut source)
    "Pure",  #818 (line in Coconut source)
    "Fail",  #819 (line in Coconut source)
    "Mempty",  #820 (line in Coconut source)
    "Empty",  #821 (line in Coconut source)
    "Deferred",  #822 (line in Coconut source)
    "DeferredBind",  #823 (line in Coconut source)
    "Lift",  #824 (line in Coconut source)
    "LiftIO",  #825 (line in Coconut source)
    "lift",  #826 (line in Coconut source)
    "liftIO",  #827 (line in Coconut source)
    "rebuild",  #828 (line in Coconut source)
    "pure_as",  #829 (line in Coconut source)
    "fail_as",  #830 (line in Coconut source)
    "mempty_as",  #831 (line in Coconut source)
    "empty_as",  #832 (line in Coconut source)
    "mempty",  #833 (line in Coconut source)
    "empty",  #834 (line in Coconut source)
    "pure",  #835 (line in Coconut source)
    "return_",  #836 (line in Coconut source)
    "fail",  #837 (line in Coconut source)
    "asTypeOf",  #838 (line in Coconut source)
    "asActionOf",  #839 (line in Coconut source)
    "SupportsFmap",  #840 (line in Coconut source)
    "fmap",  #841 (line in Coconut source)
    "fmapConst",  #842 (line in Coconut source)
    "fmapFlipped",  #843 (line in Coconut source)
    "fmapConstFlipped",  #844 (line in Coconut source)
    "void",  #845 (line in Coconut source)
    "ap",  #846 (line in Coconut source)
    "liftA",  #847 (line in Coconut source)
    "liftA2",  #848 (line in Coconut source)
    "liftA3",  #849 (line in Coconut source)
    "seqAr",  #850 (line in Coconut source)
    "seqAl",  #851 (line in Coconut source)
    "apFlipped",  #852 (line in Coconut source)
    "SupportsBind",  #853 (line in Coconut source)
    "bind",  #854 (line in Coconut source)
    "bindFrom",  #855 (line in Coconut source)
    "seqM",  #856 (line in Coconut source)
    "join",  #857 (line in Coconut source)
    "kleisli",  #858 (line in Coconut source)
    "kleisliFrom",  #859 (line in Coconut source)
    "liftM",  #860 (line in Coconut source)
    "liftM2",  #861 (line in Coconut source)
    "mappend",  #862 (line in Coconut source)
    "mconcat",  #863 (line in Coconut source)
    "sconcat",  #864 (line in Coconut source)
    "stimes",  #865 (line in Coconut source)
    "alt",  #866 (line in Coconut source)
    "mplus",  #867 (line in Coconut source)
    "mzero",  #868 (line in Coconut source)
    "guard",  #869 (line in Coconut source)
    "optional"]  #870 (line in Coconut source)
