#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x98005253

# Compiled with Coconut version 3.4.0-post_dev16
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
_coconut_header_info = ('3.4.0-post_dev16', '39', True)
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


    def __bind__(self, func: T.Any) -> T.Any:  #93 (line in Coconut source)
        raise NotImplementedError  #94 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #94 (line in Coconut source)

def _type_of(example: T.Any) -> type:  #97 (line in Coconut source)
    return example if (isinstance)(example, type) else type(example)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_of)  #97 (line in Coconut source)


def _is_plain_tuple(example: T.Any) -> bool:  #101 (line in Coconut source)
    return _type_of(example) is tuple  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_plain_tuple)  #101 (line in Coconut source)


def _is_function(obj: T.Any) -> bool:  #105 (line in Coconut source)
    """Whether obj should get the function (reader) instances."""  #106 (line in Coconut source)
    return callable(obj) and not (isinstance)(obj, (_Iterable, Polymorphic))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_function)  #105 (line in Coconut source)


def _is_subtype(example: T.Any, classes: _coconut.typing.Union[type, T.Tuple[type, ...]]) -> bool:  #110 (line in Coconut source)
    return (issubclass)(_type_of(example), classes)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subtype)  #110 (line in Coconut source)


if TYPE_CHECKING:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def rebuild(example: T.Any, items: _coconut.typing.Iterable[T.Any]) -> T.Any:  #114 (line in Coconut source)
        """Build a container like example (an instance or a type) holding items."""  #114 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    @_coconut_match_params('0 example, items', {"example": 'T.Any', "items": '_coconut.typing.Iterable[T.Any]', "return": 'T.Any'})  #115 (line in Coconut source)
    def rebuild(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
        """Build a container like example (an instance or a type) holding items."""  #114 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

        if TYPE_CHECKING:  #114 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #114 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #114 (line in Coconut source)
        if not _coconut_match_check_0:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #118 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #118 (line in Coconut source)
                example = _coconut_sentinel  #118 (line in Coconut source)
                items = _coconut_sentinel  #118 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #118 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #118 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_0  #118 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_1  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                example = _coconut_match_set_name_example  #118 (line in Coconut source)
                items = _coconut_match_set_name_items  #118 (line in Coconut source)
                if _is_subtype(example, str):  #118 (line in Coconut source)

                    chars = tuple(items)  #119 (line in Coconut source)
                    return "".join(chars) if all(((isinstance)(c, str) and len(c) == 1 for c in chars)) else list(chars)  #120 (line in Coconut source)
                else:  #118 (line in Coconut source)
                    _coconut_match_check_0 = False  #118 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #121 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #121 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #121 (line in Coconut source)
                example = _coconut_sentinel  #121 (line in Coconut source)
                items = _coconut_sentinel  #121 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #121 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #121 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_2  #121 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_3  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)
                example = _coconut_match_set_name_example  #121 (line in Coconut source)
                items = _coconut_match_set_name_items  #121 (line in Coconut source)
                if _is_subtype(example, (bytes, bytearray)):  #121 (line in Coconut source)

                    byte_values = tuple(items)  #122 (line in Coconut source)
                    if not all(((isinstance)(b, int) and 0 <= b < 256 for b in byte_values)):  #123 (line in Coconut source)
                        return list(byte_values)  #123 (line in Coconut source)
                    if _is_subtype(example, bytearray):  #123 (line in Coconut source)
                        return _coconut_tail_call_of(bytearray)(byte_values)  #123 (line in Coconut source)
                    return bytes(byte_values)  #123 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    _coconut_match_check_0 = False  #121 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #128 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #128 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #128 (line in Coconut source)
                example = _coconut_sentinel  #128 (line in Coconut source)
                items = _coconut_sentinel  #128 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #128 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #128 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  #128 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_5  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                example = _coconut_match_set_name_example  #128 (line in Coconut source)
                items = _coconut_match_set_name_items  #128 (line in Coconut source)
                if _is_subtype(example, range):  #128 (line in Coconut source)

                    return list(items)  #128 (line in Coconut source)
                else:  #128 (line in Coconut source)
                    _coconut_match_check_0 = False  #128 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #129 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #129 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #129 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  # type: ignore  #129 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  # type: ignore  #129 (line in Coconut source)
                example = _coconut_sentinel  # type: ignore  #129 (line in Coconut source)
                items = _coconut_sentinel  # type: ignore  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  # type: ignore  #129 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  # type: ignore  #129 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  # type: ignore  #129 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_6  # type: ignore  #129 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_7  # type: ignore  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #129 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #129 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #129 (line in Coconut source)
                example = _coconut_match_set_name_example  # type: ignore  #129 (line in Coconut source)
                items = _coconut_match_set_name_items  # type: ignore  #129 (line in Coconut source)
                if _is_subtype(example, _Mapping):  # type: ignore  #129 (line in Coconut source)

                    return _coconut_tail_call_of(_type_of(example))(items)  # type: ignore  #129 (line in Coconut source)
                else:  # type: ignore  #129 (line in Coconut source)
                    _coconut_match_check_0 = False  # type: ignore  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #130 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #130 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #130 (line in Coconut source)
                example = _coconut_sentinel  #130 (line in Coconut source)
                items = _coconut_sentinel  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #130 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #130 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_8  #130 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_9  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)
                example = _coconut_match_set_name_example  #130 (line in Coconut source)
                items = _coconut_match_set_name_items  #130 (line in Coconut source)
                if _is_subtype(example, _Iterator) or not _is_subtype(example, _Iterable):  #130 (line in Coconut source)

                    return iter(tuple(items))  #130 (line in Coconut source)
                else:  #130 (line in Coconut source)
                    _coconut_match_check_0 = False  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #131 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #131 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #131 (line in Coconut source)
                example = _coconut_sentinel  #131 (line in Coconut source)
                items = _coconut_sentinel  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #131 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #131 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_10  #131 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_11  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                example = _coconut_match_set_name_example  #131 (line in Coconut source)
                items = _coconut_match_set_name_items  #131 (line in Coconut source)

                return makedata(_type_of(example), *items, fallback_to_init=True)  #131 (line in Coconut source)



        if _coconut_match_check_0 is False:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rebuild:', _coconut_match_args)  #114 (line in Coconut source)




@_coconut_tco  #134 (line in Coconut source)
def is_expected(x: T.Any) -> bool:  #134 (line in Coconut source)
    """
    Whether x is a Coconut Expected. Each separately compiled Coconut package
    has its own Expected class, so this recognizes any of them by interface.
    """  #138 (line in Coconut source)
    if TYPE_CHECKING:  #139 (line in Coconut source)
        return (isinstance)(x, Expected) or (type(x).__name__ == "Expected" and (hasattr)(x, "and_then") and (hasattr)(x, "result_or_else"))  #139 (line in Coconut source)
    else:  #139 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(x, Expected)  #139 (line in Coconut source)
        if _coconut_tail_operand_0:  #139 (line in Coconut source)
            return _coconut_tail_operand_0  #139 (line in Coconut source)
        _coconut_tail_operand_0 = type(x).__name__ == "Expected"  #139 (line in Coconut source)
        if not _coconut_tail_operand_0:  #139 (line in Coconut source)
            return _coconut_tail_operand_0  #139 (line in Coconut source)
        _coconut_tail_operand_0 = (hasattr)(x, "and_then")  #139 (line in Coconut source)
        if not _coconut_tail_operand_0:  #139 (line in Coconut source)
            return _coconut_tail_operand_0  #139 (line in Coconut source)
        return _coconut_tail_call_of((hasattr))(x, "result_or_else")  #139 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_expected)  #134 (line in Coconut source)


def _function_value(example: T.Any) -> bool:  #146 (line in Coconut source)
    """Whether example is a function (rather than a type), for the function instances."""  #147 (line in Coconut source)
    return _is_function(example) and not (isinstance)(example, type)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_value)  #146 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def _iterable_like(example: T.Any) -> bool:  #151 (line in Coconut source)
    """Whether example is an iterable or an iterable type, for the list instances."""  #152 (line in Coconut source)
    if TYPE_CHECKING:  #153 (line in Coconut source)
        return (isinstance)(example, _Iterable) or _is_subtype(example, _Iterable)  #153 (line in Coconut source)
    else:  #153 (line in Coconut source)
        _coconut_tail_operand_1 = (isinstance)(example, _Iterable)  #153 (line in Coconut source)
        if _coconut_tail_operand_1:  #153 (line in Coconut source)
            return _coconut_tail_operand_1  #153 (line in Coconut source)
        return _coconut_tail_call_of(_is_subtype)(example, _Iterable)  #153 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iterable_like)  #151 (line in Coconut source)


if TYPE_CHECKING:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def pure_as(x: T.Any, example: T.Any) -> T.Any:  #156 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #156 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #156 (line in Coconut source)
else:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    @_coconut_match_params('0 x, example', {"x": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #157 (line in Coconut source)
    def pure_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #156 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #156 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

        if TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #156 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #156 (line in Coconut source)
        if not _coconut_match_check_1:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #159 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #159 (line in Coconut source)
                x = _coconut_sentinel  #159 (line in Coconut source)
                example = _coconut_sentinel  #159 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #159 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #159 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #159 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_13  #159 (line in Coconut source)
                if not _coconut_match_kwargs:  #159 (line in Coconut source)
                    _coconut_match_check_1 = True  #159 (line in Coconut source)
            if _coconut_match_check_1:  #159 (line in Coconut source)
                x = _coconut_match_set_name_x  #159 (line in Coconut source)
                example = _coconut_match_set_name_example  #159 (line in Coconut source)
                if (defines)(example, "__pure__"):  #159 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__pure__"))(x)  #159 (line in Coconut source)
                else:  #159 (line in Coconut source)
                    _coconut_match_check_1 = False  #159 (line in Coconut source)

        if not _coconut_match_check_1:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #160 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #160 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #160 (line in Coconut source)
                x = _coconut_sentinel  #160 (line in Coconut source)
                example = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #160 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #160 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_15):  #160 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #160 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_15  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_1 = True  #160 (line in Coconut source)
            if _coconut_match_check_1:  #160 (line in Coconut source)
                x = _coconut_match_set_name_x  #160 (line in Coconut source)
                example = _coconut_match_set_name_example  #160 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(x)  #160 (line in Coconut source)

        if not _coconut_match_check_1:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #161 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #161 (line in Coconut source)
                x = _coconut_sentinel  #161 (line in Coconut source)
                example = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #161 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #161 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #161 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_17  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)
                x = _coconut_match_set_name_x  #161 (line in Coconut source)
                example = _coconut_match_set_name_example  #161 (line in Coconut source)
                if example is Expected:  #161 (line in Coconut source)

                    return _coconut_tail_call_of(Expected)(x)  #161 (line in Coconut source)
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
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #162 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #162 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_19):  #162 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #162 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_19  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_1 = True  #162 (line in Coconut source)
            if _coconut_match_check_1:  #162 (line in Coconut source)
                x = _coconut_match_set_name_x  #162 (line in Coconut source)
                example = _coconut_match_set_name_example  #162 (line in Coconut source)

                return const(x)  #162 (line in Coconut source)

        if not _coconut_match_check_1:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #163 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #163 (line in Coconut source)
                x = _coconut_sentinel  #163 (line in Coconut source)
                example = _coconut_sentinel  #163 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #163 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #163 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_21):  #163 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #163 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_21  #163 (line in Coconut source)
                    if not _coconut_match_kwargs:  #163 (line in Coconut source)
                        _coconut_match_check_1 = True  #163 (line in Coconut source)
            if _coconut_match_check_1:  #163 (line in Coconut source)
                x = _coconut_match_set_name_x  #163 (line in Coconut source)
                example = _coconut_match_set_name_example  #163 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, (x,))  #163 (line in Coconut source)

        if not _coconut_match_check_1:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #164 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #164 (line in Coconut source)
                example = _coconut_sentinel  #164 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #164 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_22  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_1 = True  #164 (line in Coconut source)
            if _coconut_match_check_1:  #164 (line in Coconut source)
                example = _coconut_match_set_name_example  #164 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Applicative", example)  #164 (line in Coconut source)



        if _coconut_match_check_1 is False:  #156 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pure_as:', _coconut_match_args)  #156 (line in Coconut source)




if TYPE_CHECKING:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    def fail_as(msg: str, example: T.Any) -> T.Any:  #167 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #167 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #167 (line in Coconut source)
else:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    @_coconut_match_params('0 msg, example', {"msg": 'str', "example": 'T.Any', "return": 'T.Any'})  #168 (line in Coconut source)
    def fail_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #167 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #167 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #167 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #167 (line in Coconut source)

        if TYPE_CHECKING:  #167 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #167 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #167 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #167 (line in Coconut source)
        if not _coconut_match_check_2:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #170 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #170 (line in Coconut source)
                msg = _coconut_sentinel  #170 (line in Coconut source)
                example = _coconut_sentinel  #170 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #170 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #170 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_23  #170 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_24  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_2 = True  #170 (line in Coconut source)
            if _coconut_match_check_2:  #170 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #170 (line in Coconut source)
                example = _coconut_match_set_name_example  #170 (line in Coconut source)
                if (defines)(example, "__fail__"):  #170 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__fail__"))(msg)  #170 (line in Coconut source)
                else:  #170 (line in Coconut source)
                    _coconut_match_check_2 = False  #170 (line in Coconut source)

        if not _coconut_match_check_2:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #171 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #171 (line in Coconut source)
                msg = _coconut_sentinel  #171 (line in Coconut source)
                example = _coconut_sentinel  #171 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #171 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #171 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_26):  #171 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_25  #171 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_26  #171 (line in Coconut source)
                    if not _coconut_match_kwargs:  #171 (line in Coconut source)
                        _coconut_match_check_2 = True  #171 (line in Coconut source)
            if _coconut_match_check_2:  #171 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #171 (line in Coconut source)
                example = _coconut_match_set_name_example  #171 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(error=ValueError(msg))  #171 (line in Coconut source)

        if not _coconut_match_check_2:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
            if TYPE_CHECKING:  #172 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #172 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #172 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #172 (line in Coconut source)
                msg = _coconut_sentinel  #172 (line in Coconut source)
                example = _coconut_sentinel  #172 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #172 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #172 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_27  #172 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_28  #172 (line in Coconut source)
                if not _coconut_match_kwargs:  #172 (line in Coconut source)
                    _coconut_match_check_2 = True  #172 (line in Coconut source)
            if _coconut_match_check_2:  #172 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #172 (line in Coconut source)
                example = _coconut_match_set_name_example  #172 (line in Coconut source)
                if example is Expected:  #172 (line in Coconut source)

                    return _coconut_tail_call_of(Expected)(error=ValueError(msg))  #172 (line in Coconut source)
                else:  #172 (line in Coconut source)
                    _coconut_match_check_2 = False  #172 (line in Coconut source)

        if not _coconut_match_check_2:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
            if TYPE_CHECKING:  #173 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #173 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #173 (line in Coconut source)
                example = _coconut_sentinel  #173 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #173 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_29):  #173 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_29  #173 (line in Coconut source)
                    if not _coconut_match_kwargs:  #173 (line in Coconut source)
                        _coconut_match_check_2 = True  #173 (line in Coconut source)
            if _coconut_match_check_2:  #173 (line in Coconut source)
                example = _coconut_match_set_name_example  #173 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #173 (line in Coconut source)

        if not _coconut_match_check_2:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #174 (line in Coconut source)
            if TYPE_CHECKING:  #174 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #174 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #174 (line in Coconut source)
                msg = _coconut_sentinel  #174 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("msg" not in _coconut_match_kwargs):  #174 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[0]  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                    _coconut_match_check_2 = True  #174 (line in Coconut source)
            if _coconut_match_check_2:  #174 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #174 (line in Coconut source)

                raise ValueError(msg)  #175 (line in Coconut source)



        if _coconut_match_check_2 is False:  #167 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fail_as:', _coconut_match_args)  #167 (line in Coconut source)




if TYPE_CHECKING:  #178 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    def mempty_as(example: T.Any) -> T.Any:  #178 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #178 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #178 (line in Coconut source)
else:  #178 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #179 (line in Coconut source)
    def mempty_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #178 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #178 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #178 (line in Coconut source)

        if TYPE_CHECKING:  #178 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #178 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #178 (line in Coconut source)
        if not _coconut_match_check_3:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            if TYPE_CHECKING:  #181 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #181 (line in Coconut source)
                example = _coconut_sentinel  #181 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #181 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_30  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_3 = True  #181 (line in Coconut source)
            if _coconut_match_check_3:  #181 (line in Coconut source)
                example = _coconut_match_set_name_example  #181 (line in Coconut source)
                if (defines)(example, "__mempty__"):  #181 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__mempty__"))()  #181 (line in Coconut source)
                else:  #181 (line in Coconut source)
                    _coconut_match_check_3 = False  #181 (line in Coconut source)

        if not _coconut_match_check_3:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if TYPE_CHECKING:  #182 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #182 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #182 (line in Coconut source)
                example = _coconut_sentinel  #182 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #182 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_31  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_3 = True  #182 (line in Coconut source)
            if _coconut_match_check_3:  #182 (line in Coconut source)
                example = _coconut_match_set_name_example  #182 (line in Coconut source)
                if example is None or example is type(None):  #182 (line in Coconut source)

                    return None  #182 (line in Coconut source)
                else:  #182 (line in Coconut source)
                    _coconut_match_check_3 = False  #182 (line in Coconut source)

        if not _coconut_match_check_3:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if TYPE_CHECKING:  #183 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #183 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #183 (line in Coconut source)
                example = _coconut_sentinel  #183 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #183 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_32  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_3 = True  #183 (line in Coconut source)
            if _coconut_match_check_3:  #183 (line in Coconut source)
                example = _coconut_match_set_name_example  #183 (line in Coconut source)
                if _is_plain_tuple(example) and not (isinstance)(example, type):  #183 (line in Coconut source)

                    return tuple((mempty_as(x) for x in example))  #183 (line in Coconut source)
                else:  #183 (line in Coconut source)
                    _coconut_match_check_3 = False  #183 (line in Coconut source)

        if not _coconut_match_check_3:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #184 (line in Coconut source)
            if TYPE_CHECKING:  #184 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #184 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #184 (line in Coconut source)
                example = _coconut_sentinel  #184 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #184 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_33):  #184 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_33  #184 (line in Coconut source)
                    if not _coconut_match_kwargs:  #184 (line in Coconut source)
                        _coconut_match_check_3 = True  #184 (line in Coconut source)
            if _coconut_match_check_3:  #184 (line in Coconut source)
                example = _coconut_match_set_name_example  #184 (line in Coconut source)

                return const(mempty)  #184 (line in Coconut source)

        if not _coconut_match_check_3:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
            if TYPE_CHECKING:  #185 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #185 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #185 (line in Coconut source)
                example = _coconut_sentinel  #185 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #185 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_34  #185 (line in Coconut source)
                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                    _coconut_match_check_3 = True  #185 (line in Coconut source)
            if _coconut_match_check_3:  #185 (line in Coconut source)
                example = _coconut_match_set_name_example  #185 (line in Coconut source)
                if _is_subtype(example, (bool, int, float, complex)):  #185 (line in Coconut source)

                    raise TypeError("numbers have multiple Monoid instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #186 (line in Coconut source)
                else:  #185 (line in Coconut source)
                    _coconut_match_check_3 = False  #185 (line in Coconut source)

        if not _coconut_match_check_3:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
            if TYPE_CHECKING:  #189 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #189 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #189 (line in Coconut source)
                example = _coconut_sentinel  #189 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #189 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_35):  #189 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_35  #189 (line in Coconut source)
                    if not _coconut_match_kwargs:  #189 (line in Coconut source)
                        _coconut_match_check_3 = True  #189 (line in Coconut source)
            if _coconut_match_check_3:  #189 (line in Coconut source)
                example = _coconut_match_set_name_example  #189 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #189 (line in Coconut source)

        if not _coconut_match_check_3:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #190 (line in Coconut source)
            if TYPE_CHECKING:  #190 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #190 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #190 (line in Coconut source)
                example = _coconut_sentinel  #190 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #190 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_36  #190 (line in Coconut source)
                if not _coconut_match_kwargs:  #190 (line in Coconut source)
                    _coconut_match_check_3 = True  #190 (line in Coconut source)
            if _coconut_match_check_3:  #190 (line in Coconut source)
                example = _coconut_match_set_name_example  #190 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Monoid", example)  #190 (line in Coconut source)



        if _coconut_match_check_3 is False:  #178 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mempty_as:', _coconut_match_args)  #178 (line in Coconut source)




if TYPE_CHECKING:  #193 (line in Coconut source)
    @_coconut_tco  #193 (line in Coconut source)
    def empty_as(example: T.Any) -> T.Any:  #193 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #193 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #193 (line in Coconut source)
else:  #193 (line in Coconut source)
    @_coconut_tco  #193 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #194 (line in Coconut source)
    def empty_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #193 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #193 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #193 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #193 (line in Coconut source)

        if TYPE_CHECKING:  #193 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #193 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #193 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #193 (line in Coconut source)
        if not _coconut_match_check_4:  #196 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #196 (line in Coconut source)
                example = _coconut_sentinel  #196 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #196 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_37  #196 (line in Coconut source)
                if not _coconut_match_kwargs:  #196 (line in Coconut source)
                    _coconut_match_check_4 = True  #196 (line in Coconut source)
            if _coconut_match_check_4:  #196 (line in Coconut source)
                example = _coconut_match_set_name_example  #196 (line in Coconut source)
                if (defines)(example, "__empty__"):  #196 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__empty__"))()  #196 (line in Coconut source)
                else:  #196 (line in Coconut source)
                    _coconut_match_check_4 = False  #196 (line in Coconut source)

        if not _coconut_match_check_4:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #197 (line in Coconut source)
            if TYPE_CHECKING:  #197 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #197 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #197 (line in Coconut source)
                example = _coconut_sentinel  #197 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #197 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_38):  #197 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_38  #197 (line in Coconut source)
                    if not _coconut_match_kwargs:  #197 (line in Coconut source)
                        _coconut_match_check_4 = True  #197 (line in Coconut source)
            if _coconut_match_check_4:  #197 (line in Coconut source)
                example = _coconut_match_set_name_example  #197 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #197 (line in Coconut source)

        if not _coconut_match_check_4:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #198 (line in Coconut source)
            if TYPE_CHECKING:  #198 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #198 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #198 (line in Coconut source)
                example = _coconut_sentinel  #198 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #198 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_39  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_4 = True  #198 (line in Coconut source)
            if _coconut_match_check_4:  #198 (line in Coconut source)
                example = _coconut_match_set_name_example  #198 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Alternative", example)  #198 (line in Coconut source)



        if _coconut_match_check_4 is False:  #193 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def empty_as:', _coconut_match_args)  #193 (line in Coconut source)




class Pure(_coconut.collections.namedtuple("Pure", ('val',)), Polymorphic):  #201 (line in Coconut source)
    """
    pure(x) before it knows what Applicative it's in;
    resolved using the __pure__ method (see asTypeOf)
    """  #205 (line in Coconut source)

    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ('val',)  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (val,) = _coconut.data_field_getters(1)  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)

    @_coconut_tco  #207 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #207 (line in Coconut source)
        return _coconut_tail_call_of(pure_as)(self.val, example)  #208 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #210 (line in Coconut source)
        return Pure(func(self.val))  #211 (line in Coconut source)


    @_coconut_tco  #213 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #213 (line in Coconut source)
        return _coconut_tail_call_of(func)(self.val)  #214 (line in Coconut source)


    def __call__(self, *args: T.Any, **kwargs: T.Any) -> T.Any:  #216 (line in Coconut source)
        """pure in the function (reader) Applicative ignores its argument"""  #217 (line in Coconut source)
        return self.val  #218 (line in Coconut source)


    def __repr__(self) -> str:  #220 (line in Coconut source)
        return "pure(" + repr(self.val) + ")"  #221 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #221 (line in Coconut source)

class Fail(_coconut.collections.namedtuple("Fail", ('msg',)), Polymorphic):  #224 (line in Coconut source)
    """
    fail(msg) before it knows what MonadFail it's in;
    resolved using the __fail__ method (see asTypeOf)
    """  #228 (line in Coconut source)

    __slots__ = ()  #224 (line in Coconut source)
    _coconut_is_data = True  #224 (line in Coconut source)
    __match_args__ = ('msg',)  #224 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #224 (line in Coconut source)
    def __eq__(self, other):  #224 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #224 (line in Coconut source)
    def __hash__(self):  #224 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #224 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #224 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #224 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #224 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #224 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #224 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #224 (line in Coconut source)

    @_coconut_tco  #230 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #230 (line in Coconut source)
        return _coconut_tail_call_of(fail_as)(self.msg, example)  #231 (line in Coconut source)


    def __bool__(self) -> bool:  #233 (line in Coconut source)
        return False  #233 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #235 (line in Coconut source)
        return self  #235 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #237 (line in Coconut source)
        return self  #237 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #239 (line in Coconut source)
        return ()  #239 (line in Coconut source)


    def __repr__(self) -> str:  #241 (line in Coconut source)
        return "fail(" + repr(self.msg) + ")"  #242 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #242 (line in Coconut source)

class Deferred(_coconut.collections.namedtuple("Deferred", ('inner', 'op')), Polymorphic):  #245 (line in Coconut source)
    """
    The result of fmap, etc., on a placeholder that can't be applied until
    the placeholder's type is known (like lift(m) or liftIO(io)); resolving
    it resolves inner and then applies op.
    """  #250 (line in Coconut source)

    __slots__ = ()  #245 (line in Coconut source)
    _coconut_is_data = True  #245 (line in Coconut source)
    __match_args__ = ('inner', 'op')  #245 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #245 (line in Coconut source)
    def __eq__(self, other):  #245 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #245 (line in Coconut source)
    def __hash__(self):  #245 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #245 (line in Coconut source)
    if not TYPE_CHECKING:  #245 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #245 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #245 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #245 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #245 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, op,) = _coconut.data_field_getters(2)  #245 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #245 (line in Coconut source)

    @_coconut_tco  #252 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #252 (line in Coconut source)
        return _coconut_tail_call_of(self.op)((asTypeOf)(self.inner, example))  #253 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #255 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #256 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #258 (line in Coconut source)
        return DeferredBind(self, func)  #259 (line in Coconut source)


    def __repr__(self) -> str:  #261 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #261 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #261 (line in Coconut source)

class DeferredBind(_coconut.collections.namedtuple("DeferredBind", ('inner', 'func')), Polymorphic):  #264 (line in Coconut source)
    """
    Like Deferred, for bind: what func returns is resolved at the same type
    as inner, so it's clear by then that it's in that monad.
    """  #268 (line in Coconut source)

    __slots__ = ()  #264 (line in Coconut source)
    _coconut_is_data = True  #264 (line in Coconut source)
    __match_args__ = ('inner', 'func')  #264 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #264 (line in Coconut source)
    def __eq__(self, other):  #264 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #264 (line in Coconut source)
    def __hash__(self):  #264 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #264 (line in Coconut source)
    if not TYPE_CHECKING:  #264 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #264 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #264 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #264 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #264 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, func,) = _coconut.data_field_getters(2)  #264 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #264 (line in Coconut source)

    @_coconut_tco  #270 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #270 (line in Coconut source)
        return _coconut_tail_call_of((bind))(((asTypeOf)(self.inner, example)), (_coconut_base_compose(self.func, (_coconut_complex_partial(asTypeOf, {1: example}, 2, ()), 0, False))))  #271 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #273 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #274 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #276 (line in Coconut source)
        return DeferredBind(self, func)  #277 (line in Coconut source)


    def __repr__(self) -> str:  #279 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #279 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #279 (line in Coconut source)

class ByType(_coconut.collections.namedtuple("ByType", ('name', 'at')), Polymorphic):  #282 (line in Coconut source)
    """
    A class method's result before its type is known, for methods that the
    prelude looks up with a function: at(example) gives it at a type.
    """  #286 (line in Coconut source)

    __slots__ = ()  #282 (line in Coconut source)
    _coconut_is_data = True  #282 (line in Coconut source)
    __match_args__ = ('name', 'at')  #282 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #282 (line in Coconut source)
    def __eq__(self, other):  #282 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #282 (line in Coconut source)
    def __hash__(self):  #282 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #282 (line in Coconut source)
    if not TYPE_CHECKING:  #282 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #282 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #282 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #282 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #282 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, at,) = _coconut.data_field_getters(2)  #282 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #282 (line in Coconut source)

    @_coconut_tco  #288 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #288 (line in Coconut source)
        return _coconut_tail_call_of(self.at)(example)  #289 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #291 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #292 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #294 (line in Coconut source)
        return DeferredBind(self, func)  #295 (line in Coconut source)


    def __repr__(self) -> str:  #297 (line in Coconut source)
        return "<{_coconut_format_0}>".format(_coconut_format_0=(self.name))  #297 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #297 (line in Coconut source)

class Lift(_coconut.collections.namedtuple("Lift", ('m',)), Polymorphic):  #300 (line in Coconut source)
    """
    lift(m) before it knows what monad transformer it's lifting into;
    resolved using the __lift__ method (see asTypeOf)
    """  #304 (line in Coconut source)

    __slots__ = ()  #300 (line in Coconut source)
    _coconut_is_data = True  #300 (line in Coconut source)
    __match_args__ = ('m',)  #300 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #300 (line in Coconut source)
    def __eq__(self, other):  #300 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #300 (line in Coconut source)
    def __hash__(self):  #300 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #300 (line in Coconut source)
    if not TYPE_CHECKING:  #300 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #300 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #300 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #300 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #300 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #300 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #300 (line in Coconut source)

    @_coconut_tco  #306 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #306 (line in Coconut source)
        if (defines)(example, "__lift__"):  #307 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__lift__"))(self.m)  #307 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadTrans", example)  #307 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #309 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #310 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #312 (line in Coconut source)
        return DeferredBind(self, func)  #313 (line in Coconut source)


    def __repr__(self) -> str:  #315 (line in Coconut source)
        return "lift(" + repr(self.m) + ")"  #315 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #315 (line in Coconut source)

class LiftIO(_coconut.collections.namedtuple("LiftIO", ('io',)), Polymorphic):  #318 (line in Coconut source)
    """
    liftIO(io) before it knows what monad it's lifting into;
    resolved using the __liftIO__ method (see asTypeOf)
    """  #322 (line in Coconut source)

    __slots__ = ()  #318 (line in Coconut source)
    _coconut_is_data = True  #318 (line in Coconut source)
    __match_args__ = ('io',)  #318 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #318 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #318 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #318 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #318 (line in Coconut source)
    def __eq__(self, other):  #318 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #318 (line in Coconut source)
    def __hash__(self):  #318 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #318 (line in Coconut source)
    if not TYPE_CHECKING:  #318 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #318 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #318 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #318 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #318 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (io,) = _coconut.data_field_getters(1)  #318 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #318 (line in Coconut source)

    @_coconut_tco  #324 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #324 (line in Coconut source)
        if (defines)(example, "__liftIO__"):  #325 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__liftIO__"))(self.io)  #325 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadIO", example)  #325 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #327 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #328 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #330 (line in Coconut source)
        return DeferredBind(self, func)  #331 (line in Coconut source)


    def __repr__(self) -> str:  #333 (line in Coconut source)
        return "liftIO(" + repr(self.io) + ")"  #333 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #333 (line in Coconut source)

def lift(m: T.Any) -> T.Any:  #336 (line in Coconut source)
    """
    lift :: (MonadTrans t, Monad m) => m a -> t m a
    -- lift is overridden by the static __lift__ method of monad transformers
    """  #340 (line in Coconut source)
    return Lift(m)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift)  #336 (line in Coconut source)


def liftIO(io: T.Any) -> T.Any:  #344 (line in Coconut source)
    """
    liftIO :: MonadIO m => IO a -> m a
    -- liftIO is overridden by the static __liftIO__ method (which IO and
    --  the monad transformers define)
    """  #349 (line in Coconut source)
    return LiftIO(io)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIO)  #344 (line in Coconut source)


class Mempty(_coconut.collections.namedtuple("Mempty", ()), Polymorphic):  #353 (line in Coconut source)
    """
    mempty before it knows what Monoid it's in;
    resolved using the __mempty__ method (see asTypeOf)
    """  #357 (line in Coconut source)

    __slots__ = ()  #353 (line in Coconut source)
    _coconut_is_data = True  #353 (line in Coconut source)
    __match_args__ = ()  #353 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #353 (line in Coconut source)
    def __eq__(self, other):  #353 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #353 (line in Coconut source)
    def __hash__(self):  #353 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #353 (line in Coconut source)
    if not TYPE_CHECKING:  #353 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #353 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #353 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #353 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #353 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #353 (line in Coconut source)

    @_coconut_tco  #359 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #359 (line in Coconut source)
        return _coconut_tail_call_of(mempty_as)(example)  #360 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> T.Any:  #362 (line in Coconut source)
        return other  #362 (line in Coconut source)


    def __repr__(self) -> str:  #364 (line in Coconut source)
        return "mempty"  #364 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #364 (line in Coconut source)

class Empty(_coconut.collections.namedtuple("Empty", ()), Polymorphic):  #367 (line in Coconut source)
    """
    empty before it knows what Alternative it's in;
    resolved using the __empty__ method (see asTypeOf)
    """  #371 (line in Coconut source)

    __slots__ = ()  #367 (line in Coconut source)
    _coconut_is_data = True  #367 (line in Coconut source)
    __match_args__ = ()  #367 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #367 (line in Coconut source)
    def __eq__(self, other):  #367 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #367 (line in Coconut source)
    def __hash__(self):  #367 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #367 (line in Coconut source)
    if not TYPE_CHECKING:  #367 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #367 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #367 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #367 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #367 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #367 (line in Coconut source)

    @_coconut_tco  #373 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #373 (line in Coconut source)
        return _coconut_tail_call_of(empty_as)(example)  #374 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #376 (line in Coconut source)
        return self  #376 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #378 (line in Coconut source)
        return self  #378 (line in Coconut source)


    def __alt__(self, other: T.Any) -> T.Any:  #380 (line in Coconut source)
        return other  #380 (line in Coconut source)


    def __repr__(self) -> str:  #382 (line in Coconut source)
        return "empty"  #382 (line in Coconut source)


#: mempty :: Monoid a => a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #382 (line in Coconut source)

mempty: T.Any = Mempty()  #386 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #386 (line in Coconut source)

#: empty :: Alternative f => f a
empty: T.Any = Empty()  #389 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #389 (line in Coconut source)


def pure(x: T.Any) -> T.Any:  #392 (line in Coconut source)
    """
    pure :: Applicative f => a -> f a
    -- pure is overridden by the __pure__ method;
    --  until it meets a value of a concrete Applicative,
    --  pure(x) is a placeholder that acts like any Applicative
    """  #398 (line in Coconut source)
    return Pure(x)  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure)  #392 (line in Coconut source)


return_ = pure  #402 (line in Coconut source)


def fail(msg: str) -> T.Any:  #405 (line in Coconut source)
    """
    fail :: MonadFail m => String -> m a
    -- fail is overridden by the __fail__ method
    """  #409 (line in Coconut source)
    return Fail(msg)  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail)  #405 (line in Coconut source)


_RESOLUTION_LIMIT = 8  #413 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def _resolve(x: T.Any, y: T.Any, depth: int=0) -> T.Any:  #416 (line in Coconut source)
    while True:  #416 (line in Coconut source)
        if depth < _RESOLUTION_LIMIT and (isinstance)(x, Polymorphic) and not (isinstance)(y, Polymorphic):  #417 (line in Coconut source)
            try:  #418 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #418 (line in Coconut source)
            except _coconut.NameError:  #418 (line in Coconut source)
                _coconut_tre_check_0 = False  #418 (line in Coconut source)
            if _coconut_tre_check_0:  #418 (line in Coconut source)
                (x, y, depth,) = (x.resolve_as(y), y, depth + 1,)  #418 (line in Coconut source)
                continue  #418 (line in Coconut source)
            else:  #418 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.resolve_as(y), y, depth + 1)  #418 (line in Coconut source)

        if (isinstance)(x, Generalizable) and not (isinstance)(y, type(x)) and (defines)(y, "__lift__"):  #419 (line in Coconut source)
            try:  #420 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #420 (line in Coconut source)
            except _coconut.NameError:  #420 (line in Coconut source)
                _coconut_tre_check_0 = False  #420 (line in Coconut source)
            if _coconut_tre_check_0:  #420 (line in Coconut source)
                (x, y, depth,) = (x.generalize(), y, depth,)  #420 (line in Coconut source)
                continue  #420 (line in Coconut source)
            else:  #420 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.generalize(), y, depth)  #420 (line in Coconut source)

        return x  #421 (line in Coconut source)
        return None  #416 (line in Coconut source)


_coconut_recursive_func_0 = _resolve  #416 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve)  #416 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #424 (line in Coconut source)

@_coconut_tco  #424 (line in Coconut source)
def asTypeOf(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #424 (line in Coconut source)
    """
    asTypeOf :: a -> a -> a
    -- asTypeOf(x, y) is x, but with the placeholders pure(...), fail(...),
    --  mempty, and empty resolved to the type of y
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of(_resolve)(x, y)  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTypeOf)  #424 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #433 (line in Coconut source)

def asActionOf(x: _coconut_typevar_A_2, example: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #433 (line in Coconut source)
    """asTypeOf, for running actions, where it's a mistake if x turns out to be something else."""  #434 (line in Coconut source)
    resolved = (asTypeOf)(x, example)  #435 (line in Coconut source)
    if (isinstance)(resolved, type(example)):  #436 (line in Coconut source)
        return resolved  #437 (line in Coconut source)
    hint = ("an action of the monad inside a transformer needs lift or liftIO" if (defines)(resolved, "__bind__") else ("to make a plain value into an action, use pure(value); if it's the result of an await, await binds " + "tighter than any operator, so put parentheses around all of the action, as in await (m `catch` f)"))  #438 (line in Coconut source)
    raise TypeError("expected an action of {_coconut_format_0}, but got {_coconut_format_1!r} ({_coconut_format_2})".format(_coconut_format_0=(type(example).__name__), _coconut_format_1=(resolved), _coconut_format_2=(hint)))  #445 (line in Coconut source)


# Functor:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asActionOf)  #433 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #451 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #451 (line in Coconut source)
class SupportsFmap(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #451 (line in Coconut source)
    """Anything with an __fmap__ method."""  #452 (line in Coconut source)
    def __fmap__(self, func: _coconut_typevar_F_0, /) -> _coconut_typevar_R_0:  #453 (line in Coconut source)
        return bot  #453 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #453 (line in Coconut source)

if TYPE_CHECKING:  #456 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #456 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #456 (line in Coconut source)
    _coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #456 (line in Coconut source)
    _coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #456 (line in Coconut source)
    @_coconut.typing.overload  #456 (line in Coconut source)
    @_coconut_tco  #456 (line in Coconut source)
    def fmap(func: _coconut_typevar_F_1, obj: SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #456 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #456 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #456 (line in Coconut source)
    @_coconut.typing.overload  #456 (line in Coconut source)
    @_coconut_tco  #456 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #456 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #456 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #456 (line in Coconut source)
    @_coconut.typing.overload  #456 (line in Coconut source)
    @_coconut_tco  #456 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Sequence[_coconut_typevar_A_3]) -> _coconut.typing.Sequence[_coconut_typevar_B_0]:  #456 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #456 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #456 (line in Coconut source)
    @_coconut.typing.overload  #456 (line in Coconut source)
    @_coconut_tco  #456 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[str], str], obj: str) -> str:  #456 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #456 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #456 (line in Coconut source)
    @_coconut.typing.overload  #456 (line in Coconut source)
    @_coconut_tco  #456 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: T.Tuple[_coconut_typevar_A_3, ...]) -> T.Tuple[_coconut_typevar_B_0, ...]:  #456 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #456 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #456 (line in Coconut source)
    @_coconut.typing.overload  #456 (line in Coconut source)
    @_coconut_tco  #456 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #456 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #456 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #456 (line in Coconut source)
    @_coconut.typing.overload  #456 (line in Coconut source)
    @_coconut_tco  #456 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Callable[..., _coconut_typevar_A_3]) -> _coconut.typing.Callable[..., _coconut_typevar_B_0]:  #456 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #456 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #456 (line in Coconut source)
    @_coconut.typing.overload  #456 (line in Coconut source)
    @_coconut_tco  #456 (line in Coconut source)
    def fmap(func: T.Any, obj: T.Any) -> T.Any:  #456 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #456 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #456 (line in Coconut source)
    @_coconut_tco  #456 (line in Coconut source)
    def fmap(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #456 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #456 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #456 (line in Coconut source)
else:  #456 (line in Coconut source)
    @_coconut_tco  #456 (line in Coconut source)
    @_coconut_match_params(('0 func, obj', '1 _coconut_match_arg_0, obj'))  #461 (line in Coconut source)
    def fmap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #456 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #456 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #456 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #456 (line in Coconut source)

        if TYPE_CHECKING:  #456 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #456 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #456 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #456 (line in Coconut source)
        if not _coconut_match_check_5:  #471 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #471 (line in Coconut source)
            if TYPE_CHECKING:  #471 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #471 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #471 (line in Coconut source)
                func = _coconut_sentinel  #471 (line in Coconut source)
                obj = _coconut_sentinel  #471 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #471 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #471 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #471 (line in Coconut source)
                if (declares)(_coconut_match_temp_41, "__fmap__"):  #471 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_40  #471 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_41  #471 (line in Coconut source)
                    if not _coconut_match_kwargs:  #471 (line in Coconut source)
                        _coconut_match_check_5 = True  #471 (line in Coconut source)
            if _coconut_match_check_5:  #471 (line in Coconut source)
                func = _coconut_match_set_name_func  #471 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #471 (line in Coconut source)

                return _coconut_tail_call_of(method(obj, "__fmap__"))(func)  #471 (line in Coconut source)

        if not _coconut_match_check_5:  #472 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #472 (line in Coconut source)
            if TYPE_CHECKING:  #472 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #472 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #472 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #472 (line in Coconut source)
                func = _coconut_sentinel  #472 (line in Coconut source)
                obj = _coconut_sentinel  #472 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #472 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #472 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #472 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_43):  #472 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_42  #472 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_43  #472 (line in Coconut source)
                    if not _coconut_match_kwargs:  #472 (line in Coconut source)
                        _coconut_match_check_5 = True  #472 (line in Coconut source)
            if _coconut_match_check_5:  #472 (line in Coconut source)
                func = _coconut_match_set_name_func  #472 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #472 (line in Coconut source)
                if not (defines)(obj, "__fmap__"):  #472 (line in Coconut source)
# (a String is a list of Chars, so this gives back a str only for Char results,
                    return _coconut_forward_compose(obj, func)  #472 (line in Coconut source)

#  where Coconut's fmap would join longer strs or raise on anything else)
                else:  #472 (line in Coconut source)
                    _coconut_match_check_5 = False  #472 (line in Coconut source)

        if not _coconut_match_check_5:  #475 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #475 (line in Coconut source)
            if TYPE_CHECKING:  #475 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #475 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #475 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #475 (line in Coconut source)
                func = _coconut_sentinel  #475 (line in Coconut source)
                obj = _coconut_sentinel  #475 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #475 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #475 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #475 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_45, (str, bytes, bytearray)):  #475 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_44  #475 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_45  #475 (line in Coconut source)
                    if not _coconut_match_kwargs:  #475 (line in Coconut source)
                        _coconut_match_check_5 = True  #475 (line in Coconut source)
            if _coconut_match_check_5:  #475 (line in Coconut source)
                func = _coconut_match_set_name_func  #475 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #475 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(obj, map(func, obj))  #475 (line in Coconut source)

        if not _coconut_match_check_5:  #476 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #476 (line in Coconut source)
            if TYPE_CHECKING:  #476 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #476 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #476 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_sentinel  #476 (line in Coconut source)
                obj = _coconut_sentinel  #476 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #476 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #476 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_46  #476 (line in Coconut source)
                if not _coconut_match_kwargs:  #476 (line in Coconut source)
                    _coconut_match_check_5 = True  #476 (line in Coconut source)
            if _coconut_match_check_5:  #476 (line in Coconut source)
                _coconut_match_check_5 = False  #476 (line in Coconut source)
                if not _coconut_match_check_5:  #476 (line in Coconut source)
                    if _coconut_match_temp_46 is None:  #476 (line in Coconut source)
                        _coconut_match_check_5 = True  #476 (line in Coconut source)
# (Coconut's fmap maps a Mapping's items and rebuilds it; Haskell's maps its values)
                if not _coconut_match_check_5:  #476 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_46, (int, float, complex)):  #476 (line in Coconut source)
                        _coconut_match_check_5 = True  #476 (line in Coconut source)


            if _coconut_match_check_5:  #476 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #476 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Functor", obj)  #476 (line in Coconut source)


        if not _coconut_match_check_5:  #478 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #478 (line in Coconut source)
            if TYPE_CHECKING:  #478 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #478 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #478 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #478 (line in Coconut source)
                func = _coconut_sentinel  #478 (line in Coconut source)
                obj = _coconut_sentinel  #478 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #478 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #478 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #478 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_48, _Mapping):  #478 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_47  #478 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_48  #478 (line in Coconut source)
                    if not _coconut_match_kwargs:  #478 (line in Coconut source)
                        _coconut_match_check_5 = True  #478 (line in Coconut source)
            if _coconut_match_check_5:  #478 (line in Coconut source)
                func = _coconut_match_set_name_func  #478 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #478 (line in Coconut source)
                if not (defines)(obj, "__fmap__"):  #478 (line in Coconut source)

                    if TYPE_CHECKING:  #479 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #479 (line in Coconut source)
                    else:  #479 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #479 (line in Coconut source)
                        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #479 (line in Coconut source)
                            _coconut_match_check_6 = False  #479 (line in Coconut source)
                            if TYPE_CHECKING:  #479 (line in Coconut source)
                                _coconut_match_set_name_k = _coconut_sentinel  #479 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_sentinel  #479 (line in Coconut source)
                                k = _coconut_sentinel  #479 (line in Coconut source)
                                v = _coconut_sentinel  #479 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #479 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #479 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #479 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut_match_args[0]  #479 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_49) == 2):  #479 (line in Coconut source)
                                    _coconut_match_set_name_k = _coconut_match_temp_49[0]  #479 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_49[1]  #479 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #479 (line in Coconut source)
                                        _coconut_match_check_6 = True  #479 (line in Coconut source)
                            if _coconut_match_check_6:  #479 (line in Coconut source)
                                k = _coconut_match_set_name_k  #479 (line in Coconut source)
                                v = _coconut_match_set_name_v  #479 (line in Coconut source)
                            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #479 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, obj `isinstance` _Mapping if not obj `defines` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #479 (line in Coconut source)
                            if _coconut_match_check_6 is False:  #479 (line in Coconut source)
                                raise _coconut_FunctionMatchError('case(func, obj `isinstance` _Mapping if not obj `defines` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)', _coconut_match_args)  #479 (line in Coconut source)
                            return (k, func(v))  #479 (line in Coconut source)

                    return _coconut_tail_call_of(_builtin_fmap)((((lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), obj)  #478 (line in Coconut source)
                else:  #478 (line in Coconut source)
                    _coconut_match_check_5 = False  #478 (line in Coconut source)

        if not _coconut_match_check_5:  #479 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #479 (line in Coconut source)
            if TYPE_CHECKING:  #479 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #479 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #479 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #479 (line in Coconut source)
                func = _coconut_sentinel  #479 (line in Coconut source)
                obj = _coconut_sentinel  #479 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #479 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #479 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #479 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_50  #479 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_51  #479 (line in Coconut source)
                if not _coconut_match_kwargs:  #479 (line in Coconut source)
                    _coconut_match_check_5 = True  #479 (line in Coconut source)
            if _coconut_match_check_5:  #479 (line in Coconut source)
                func = _coconut_match_set_name_func  #479 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #479 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_fmap)(func, obj)  #479 (line in Coconut source)



        if _coconut_match_check_5 is False:  #456 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\fmap[A, B, R, F]:', _coconut_match_args)  #456 (line in Coconut source)




@_coconut_tco  #482 (line in Coconut source)
def fmapConst(x: T.Any, obj: T.Any) -> T.Any:  #482 (line in Coconut source)
    """
    fmapConst :: Functor f => a -> f b -> f a
    fmapConst = (<$)
    """  #486 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(x), obj)  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConst)  #482 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def fmapFlipped(obj: T.Any, func: T.Any) -> T.Any:  #490 (line in Coconut source)
    """
    import Data.Functor
    fmapFlipped :: Functor f => f a -> (a -> b) -> f b
    fmapFlipped = (<&>)
    """  #495 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, obj)  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapFlipped)  #490 (line in Coconut source)


@_coconut_tco  #499 (line in Coconut source)
def fmapConstFlipped(obj: T.Any, x: T.Any) -> T.Any:  #499 (line in Coconut source)
    """
    import Data.Functor
    fmapConstFlipped :: Functor f => f a -> b -> f b
    fmapConstFlipped = ($>)
    """  #504 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)(x, obj)  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConstFlipped)  #499 (line in Coconut source)


@_coconut_tco  #508 (line in Coconut source)
def void(obj: T.Any) -> T.Any:  #508 (line in Coconut source)
    """
    import Data.Functor
    void :: Functor f => f a -> f ()
    """  #512 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)((), obj)  #513 (line in Coconut source)


# Applicative:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(void)  #508 (line in Coconut source)


@_coconut_tco  #519 (line in Coconut source)
def ap(fs: T.Any, xs: T.Any) -> T.Any:  #519 (line in Coconut source)
    """
    ap :: Applicative f => f (a -> b) -> f a -> f b
    ap = (<*>)
    -- ap is overridden by the __ap__ method;
    --  the default implementation uses bind and fmap
    """  #525 (line in Coconut source)
    if (isinstance)(fs, Generalizable) or (isinstance)(xs, Generalizable):  #526 (line in Coconut source)
# (a placeholder shouldn't resolve to these, since the result might be in a transformer)
        return _coconut_tail_call_of((bind))(fs, (lambda f: fmap(f, xs)))  #528 (line in Coconut source)
    resolved_fs = (asTypeOf)(fs, xs)  #529 (line in Coconut source)
    resolved_xs = (asTypeOf)(xs, resolved_fs)  #530 (line in Coconut source)
    if (defines)(resolved_fs, "__ap__"):  #531 (line in Coconut source)
        return _coconut_tail_call_of(method(resolved_fs, "__ap__"))(resolved_xs)  #532 (line in Coconut source)
    return _coconut_tail_call_of((bind))(resolved_fs, (lambda f: fmap(f, resolved_xs)))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap)  #519 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #536 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #536 (line in Coconut source)

@_coconut_tco  #536 (line in Coconut source)
def liftA(func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_1], xs: T.Any) -> T.Any:  #536 (line in Coconut source)
    """
    liftA :: Applicative f => (a -> b) -> f a -> f b
    """  #539 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, xs)  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA)  #536 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #543 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #543 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #543 (line in Coconut source)

@_coconut_tco  #543 (line in Coconut source)
def liftA2(func: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_B_2], _coconut_typevar_C_0], xs: T.Any, ys: T.Any) -> T.Any:  #543 (line in Coconut source)
    """
    liftA2 :: Applicative f => (a -> b -> c) -> f a -> f b -> f c
    -- func should be a two-argument (uncurried) function
    """  #547 (line in Coconut source)
    return _coconut_tail_call_of((ap))(fmap(_coconut_partial(_coconut_partial, func), xs), ys)  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2)  #543 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #551 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #551 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #551 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #551 (line in Coconut source)

@_coconut_tco  #551 (line in Coconut source)
def liftA3(func: _coconut.typing.Callable[[_coconut_typevar_A_6, _coconut_typevar_B_3, _coconut_typevar_C_1], _coconut_typevar_D_0], xs: T.Any, ys: T.Any, zs: T.Any) -> T.Any:  #551 (line in Coconut source)
    """
    liftA3 :: Applicative f => (a -> b -> c -> d) -> f a -> f b -> f c -> f d
    """  #554 (line in Coconut source)
    return _coconut_tail_call_of((ap))((ap)(fmap(lambda x: lambda y: lambda z: func(x, y, z), xs), ys), zs)  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA3)  #551 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def seqAr(xs: T.Any, ys: T.Any) -> T.Any:  #558 (line in Coconut source)
    """
    seqAr :: Applicative f => f a -> f b -> f b
    seqAr = (*>)
    """  #562 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda _, y: y, xs, ys)  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAr)  #558 (line in Coconut source)


@_coconut_tco  #566 (line in Coconut source)
def seqAl(xs: T.Any, ys: T.Any) -> T.Any:  #566 (line in Coconut source)
    """
    seqAl :: Applicative f => f a -> f b -> f a
    seqAl = (<*)
    """  #570 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda x, _: x, xs, ys)  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAl)  #566 (line in Coconut source)


@_coconut_tco  #574 (line in Coconut source)
def _apply_to(x: T.Any, f: T.Any) -> T.Any:  #574 (line in Coconut source)
    return _coconut_tail_call_of(f)(x)  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_to)  #574 (line in Coconut source)


@_coconut_tco  #577 (line in Coconut source)
def apFlipped(xs: T.Any, fs: T.Any) -> T.Any:  #577 (line in Coconut source)
    """
    apFlipped :: Applicative f => f a -> f (a -> b) -> f b
    apFlipped = (<**>)
    """  #581 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(_apply_to, xs, fs)  #582 (line in Coconut source)


# Monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apFlipped)  #577 (line in Coconut source)


_coconut_typevar_F_2 = _coconut.typing.TypeVar("_coconut_typevar_F_2", infer_variance=True)  #588 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #588 (line in Coconut source)
class SupportsBind(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_2, _coconut_typevar_R_2]):  #588 (line in Coconut source)
    """Anything with a __bind__ method."""  #589 (line in Coconut source)
    def __bind__(self, func: _coconut_typevar_F_2, /) -> _coconut_typevar_R_2:  #590 (line in Coconut source)
        return bot  #590 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #590 (line in Coconut source)

def _flat_items(m: T.Any, func: T.Any) -> T.Iterator[T.Any]:  #593 (line in Coconut source)
    return (y for x in m for y in (_foldable_items)(((asTypeOf)(func(x), m))))  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat_items)  #593 (line in Coconut source)


@_coconut_tco  #597 (line in Coconut source)
def _foldable_items(xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #597 (line in Coconut source)
    if (defines)(xs, "__toList__"):  #598 (line in Coconut source)
        return _coconut_tail_call_of(method(xs, "__toList__"))()  #598 (line in Coconut source)
    return xs  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldable_items)  #597 (line in Coconut source)


@_coconut_tco  #601 (line in Coconut source)
def _is_polymorphic_monad(m: T.Any) -> bool:  #601 (line in Coconut source)
    if TYPE_CHECKING:  #602 (line in Coconut source)
        return (isinstance)(m, Polymorphic) and (defines)(m, "__bind__")  #602 (line in Coconut source)
    else:  #602 (line in Coconut source)
        _coconut_tail_operand_2 = (isinstance)(m, Polymorphic)  #602 (line in Coconut source)
        if not _coconut_tail_operand_2:  #602 (line in Coconut source)
            return _coconut_tail_operand_2  #602 (line in Coconut source)
        return _coconut_tail_call_of((defines))(m, "__bind__")  #602 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_polymorphic_monad)  #601 (line in Coconut source)


if TYPE_CHECKING:  #605 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #605 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #605 (line in Coconut source)
    _coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #605 (line in Coconut source)
    _coconut_typevar_F_3 = _coconut.typing.TypeVar("_coconut_typevar_F_3", infer_variance=True)  #605 (line in Coconut source)
    @_coconut.typing.overload  #605 (line in Coconut source)
    @_coconut_tco  #605 (line in Coconut source)
    def bind(m: SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], func: _coconut_typevar_F_3) -> _coconut_typevar_R_3:  #605 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #605 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #605 (line in Coconut source)
    @_coconut.typing.overload  #605 (line in Coconut source)
    @_coconut_tco  #605 (line in Coconut source)
    def bind(m: _coconut.typing.Sequence[_coconut_typevar_A_7], func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut.typing.Sequence[_coconut_typevar_B_4]]) -> _coconut.typing.Sequence[_coconut_typevar_B_4]:  #605 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #605 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #605 (line in Coconut source)
    @_coconut.typing.overload  #605 (line in Coconut source)
    @_coconut_tco  #605 (line in Coconut source)
    def bind(m: T.Tuple[_coconut_typevar_A_7, ...], func: _coconut.typing.Callable[[_coconut_typevar_A_7], T.Tuple[_coconut_typevar_B_4, ...]]) -> T.Tuple[_coconut_typevar_B_4, ...]:  #605 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #605 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #605 (line in Coconut source)
    @_coconut.typing.overload  #605 (line in Coconut source)
    @_coconut_tco  #605 (line in Coconut source)
    def bind(m: T.Any, func: T.Any) -> T.Any:  #605 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #605 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #605 (line in Coconut source)
    @_coconut_tco  #605 (line in Coconut source)
    def bind(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #605 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #605 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #605 (line in Coconut source)
else:  #605 (line in Coconut source)
    @_coconut_tco  #605 (line in Coconut source)
    @_coconut_match_params('0 m, func')  #612 (line in Coconut source)
    def bind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #605 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #605 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #605 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #605 (line in Coconut source)

        if TYPE_CHECKING:  #605 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #605 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #605 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #605 (line in Coconut source)
        if not _coconut_match_check_7:  #617 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #617 (line in Coconut source)
            if TYPE_CHECKING:  #617 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #617 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #617 (line in Coconut source)
                m = _coconut_sentinel  #617 (line in Coconut source)
                func = _coconut_sentinel  #617 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #617 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #617 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #617 (line in Coconut source)
                if (_is_polymorphic_monad)(_coconut_match_temp_52):  #617 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_52  #617 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_53  #617 (line in Coconut source)
                    if not _coconut_match_kwargs:  #617 (line in Coconut source)
                        _coconut_match_check_7 = True  #617 (line in Coconut source)
            if _coconut_match_check_7:  #617 (line in Coconut source)
                m = _coconut_match_set_name_m  #617 (line in Coconut source)
                func = _coconut_match_set_name_func  #617 (line in Coconut source)
# (these resolve func's placeholders themselves, since func might return an
                return _coconut_tail_call_of(method(m, "__bind__"))(func)  #617 (line in Coconut source)

#  action of a monad transformer)

        if not _coconut_match_check_7:  #620 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #620 (line in Coconut source)
            if TYPE_CHECKING:  #620 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #620 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #620 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #620 (line in Coconut source)
                m = _coconut_sentinel  #620 (line in Coconut source)
                func = _coconut_sentinel  #620 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #620 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #620 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #620 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_54, Generalizable):  #620 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_54  #620 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_55  #620 (line in Coconut source)
                    if not _coconut_match_kwargs:  #620 (line in Coconut source)
                        _coconut_match_check_7 = True  #620 (line in Coconut source)
            if _coconut_match_check_7:  #620 (line in Coconut source)
                m = _coconut_match_set_name_m  #620 (line in Coconut source)
                func = _coconut_match_set_name_func  #620 (line in Coconut source)
# (the other cases resolve func's placeholders, like pure(x), against m)
                return _coconut_tail_call_of(m.__bind__)(func)  #620 (line in Coconut source)


        if not _coconut_match_check_7:  #622 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #622 (line in Coconut source)
            if TYPE_CHECKING:  #622 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #622 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #622 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #622 (line in Coconut source)
                m = _coconut_sentinel  #622 (line in Coconut source)
                func = _coconut_sentinel  #622 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #622 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #622 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #622 (line in Coconut source)
                if (defines)(_coconut_match_temp_56, "__bind__"):  #622 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_56  #622 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_57  #622 (line in Coconut source)
                    if not _coconut_match_kwargs:  #622 (line in Coconut source)
                        _coconut_match_check_7 = True  #622 (line in Coconut source)
            if _coconut_match_check_7:  #622 (line in Coconut source)
                m = _coconut_match_set_name_m  #622 (line in Coconut source)
                func = _coconut_match_set_name_func  #622 (line in Coconut source)

                return _coconut_tail_call_of(method(m, "__bind__"))(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)))  #622 (line in Coconut source)

        if not _coconut_match_check_7:  #623 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #623 (line in Coconut source)
            if TYPE_CHECKING:  #623 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #623 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #623 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #623 (line in Coconut source)
                m = _coconut_sentinel  #623 (line in Coconut source)
                func = _coconut_sentinel  #623 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #623 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #623 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #623 (line in Coconut source)
                if (defines)(_coconut_match_temp_58, "__join__"):  #623 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_58  #623 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_59  #623 (line in Coconut source)
                    if not _coconut_match_kwargs:  #623 (line in Coconut source)
                        _coconut_match_check_7 = True  #623 (line in Coconut source)
            if _coconut_match_check_7:  #623 (line in Coconut source)
                m = _coconut_match_set_name_m  #623 (line in Coconut source)
                func = _coconut_match_set_name_func  #623 (line in Coconut source)

                return _coconut_tail_call_of(method(fmap(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)), m), "__join__"))()  #623 (line in Coconut source)

        if not _coconut_match_check_7:  #624 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #624 (line in Coconut source)
            if TYPE_CHECKING:  #624 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #624 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #624 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #624 (line in Coconut source)
                m = _coconut_sentinel  #624 (line in Coconut source)
                func = _coconut_sentinel  #624 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #624 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #624 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #624 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_60):  #624 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_60  #624 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_61  #624 (line in Coconut source)
                    if not _coconut_match_kwargs:  #624 (line in Coconut source)
                        _coconut_match_check_7 = True  #624 (line in Coconut source)
            if _coconut_match_check_7:  #624 (line in Coconut source)
                m = _coconut_match_set_name_m  #624 (line in Coconut source)
                func = _coconut_match_set_name_func  #624 (line in Coconut source)

                return _coconut_tail_call_of(m.and_then)(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)))  #624 (line in Coconut source)

        if not _coconut_match_check_7:  #625 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #625 (line in Coconut source)
            if TYPE_CHECKING:  #625 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #625 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #625 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #625 (line in Coconut source)
                m = _coconut_sentinel  #625 (line in Coconut source)
                func = _coconut_sentinel  #625 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #625 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #625 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #625 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_62):  #625 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_62  #625 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_63  #625 (line in Coconut source)
                    if not _coconut_match_kwargs:  #625 (line in Coconut source)
                        _coconut_match_check_7 = True  #625 (line in Coconut source)
            if _coconut_match_check_7:  #625 (line in Coconut source)
                m = _coconut_match_set_name_m  #625 (line in Coconut source)
                func = _coconut_match_set_name_func  #625 (line in Coconut source)

                return lambda r: func(m(r))(r)  #625 (line in Coconut source)

        if not _coconut_match_check_7:  #626 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #626 (line in Coconut source)
            if TYPE_CHECKING:  #626 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #626 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #626 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #626 (line in Coconut source)
                m = _coconut_sentinel  #626 (line in Coconut source)
                func = _coconut_sentinel  #626 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #626 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #626 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #626 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_64, _Iterator):  #626 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_64  #626 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_65  #626 (line in Coconut source)
                    if not _coconut_match_kwargs:  #626 (line in Coconut source)
                        _coconut_match_check_7 = True  #626 (line in Coconut source)
            if _coconut_match_check_7:  #626 (line in Coconut source)
                m = _coconut_match_set_name_m  #626 (line in Coconut source)
                func = _coconut_match_set_name_func  #626 (line in Coconut source)

                return _coconut_tail_call_of(_flat_items)(m, func)  #626 (line in Coconut source)

        if not _coconut_match_check_7:  #627 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #627 (line in Coconut source)
            if TYPE_CHECKING:  #627 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #627 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #627 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #627 (line in Coconut source)
                m = _coconut_sentinel  #627 (line in Coconut source)
                func = _coconut_sentinel  #627 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #627 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #627 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #627 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_66, _Iterable):  #627 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_66  #627 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_67  #627 (line in Coconut source)
                    if not _coconut_match_kwargs:  #627 (line in Coconut source)
                        _coconut_match_check_7 = True  #627 (line in Coconut source)
            if _coconut_match_check_7:  #627 (line in Coconut source)
                m = _coconut_match_set_name_m  #627 (line in Coconut source)
                func = _coconut_match_set_name_func  #627 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(m, _flat_items(m, func))  #627 (line in Coconut source)

        if not _coconut_match_check_7:  #628 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #628 (line in Coconut source)
            if TYPE_CHECKING:  #628 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #628 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #628 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #628 (line in Coconut source)
                m = _coconut_sentinel  #628 (line in Coconut source)
                func = _coconut_sentinel  #628 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #628 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #628 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #628 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_68  #628 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_69  #628 (line in Coconut source)
                if not _coconut_match_kwargs:  #628 (line in Coconut source)
                    _coconut_match_check_7 = True  #628 (line in Coconut source)
            if _coconut_match_check_7:  #628 (line in Coconut source)
                m = _coconut_match_set_name_m  #628 (line in Coconut source)
                func = _coconut_match_set_name_func  #628 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Monad", m)  #628 (line in Coconut source)



        if _coconut_match_check_7 is False:  #605 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bind[A, B, R, F]:', _coconut_match_args)  #605 (line in Coconut source)




@_coconut_tco  #631 (line in Coconut source)
def bindFrom(func: T.Any, m: T.Any) -> T.Any:  #631 (line in Coconut source)
    """
    bindFrom :: Monad m => (a -> m b) -> m a -> m b
    bindFrom = (=<<)
    """  #635 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, func)  #636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindFrom)  #631 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #639 (line in Coconut source)

@_coconut_tco  #639 (line in Coconut source)
def seqM(m1: T.Any, m2: _coconut_typevar_M_0) -> _coconut_typevar_M_0:  #639 (line in Coconut source)
    """
    seqM :: Monad m => m a -> m b -> m b
    seqM = (>>)
    """  #643 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda _: m2))  #644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqM)  #639 (line in Coconut source)


@_coconut_tco  #647 (line in Coconut source)
def join(mm: T.Any) -> T.Any:  #647 (line in Coconut source)
    """
    join :: Monad m => m (m a) -> m a
    -- join is overridden by the __join__ method, if there is one,
    --  and is otherwise bind(mm, id)
    """  #652 (line in Coconut source)
    if (defines)(mm, "__join__") and not (defines)(mm, "__bind__"):  #653 (line in Coconut source)
        return _coconut_tail_call_of(method(mm, "__join__"))()  #653 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mm, ident)  #653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #647 (line in Coconut source)


def kleisli(f: T.Any, g: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #656 (line in Coconut source)
    """
    kleisli :: Monad m => (a -> m b) -> (b -> m c) -> a -> m c
    kleisli = (>=>)
    """  #660 (line in Coconut source)
    return lambda *args, **kwargs: (bind)(f(*args, **kwargs), g)  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisli)  #656 (line in Coconut source)


@_coconut_tco  #664 (line in Coconut source)
def kleisliFrom(g: T.Any, f: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #664 (line in Coconut source)
    """
    kleisliFrom :: Monad m => (b -> m c) -> (a -> m b) -> a -> m c
    kleisliFrom = (<=<)
    """  #668 (line in Coconut source)
    return _coconut_tail_call_of(kleisli)(f, g)  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisliFrom)  #664 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #672 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #672 (line in Coconut source)

@_coconut_tco  #672 (line in Coconut source)
def liftM(func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_B_5], m: T.Any) -> T.Any:  #672 (line in Coconut source)
    """
    liftM :: Monad m => (a1 -> r) -> m a1 -> m r
    """  #675 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda x: pure(func(x))))  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM)  #672 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #679 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #679 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #679 (line in Coconut source)

@_coconut_tco  #679 (line in Coconut source)
def liftM2(func: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_B_6], _coconut_typevar_C_2], m1: T.Any, m2: T.Any) -> T.Any:  #679 (line in Coconut source)
    """
    liftM2 :: Monad m => (a1 -> a2 -> r) -> m a1 -> m a2 -> m r
    """  #682 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda x: (bind)(m2, (lambda y: pure(func(x, y))))))  #683 (line in Coconut source)


# Semigroup and Monoid:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM2)  #679 (line in Coconut source)


if TYPE_CHECKING:  #689 (line in Coconut source)
    @_coconut_tco  #689 (line in Coconut source)
    def _mappend(x: T.Any, y: T.Any) -> T.Any:  #689 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #689 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #689 (line in Coconut source)
else:  #689 (line in Coconut source)
    @_coconut_tco  #689 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #690 (line in Coconut source)
    def _mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #689 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #689 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #689 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #689 (line in Coconut source)

        if TYPE_CHECKING:  #689 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #689 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #689 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #689 (line in Coconut source)
        if not _coconut_match_check_8:  #692 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #692 (line in Coconut source)
            if TYPE_CHECKING:  #692 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #692 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #692 (line in Coconut source)
                x = _coconut_sentinel  #692 (line in Coconut source)
                y = _coconut_sentinel  #692 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #692 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #692 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #692 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_70  #692 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_71  #692 (line in Coconut source)
                if not _coconut_match_kwargs:  #692 (line in Coconut source)
                    _coconut_match_check_8 = True  #692 (line in Coconut source)
            if _coconut_match_check_8:  #692 (line in Coconut source)
                x = _coconut_match_set_name_x  #692 (line in Coconut source)
                y = _coconut_match_set_name_y  #692 (line in Coconut source)
                if (defines)(x, "__mappend__"):  #692 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__mappend__"))(y)  #692 (line in Coconut source)
                else:  #692 (line in Coconut source)
                    _coconut_match_check_8 = False  #692 (line in Coconut source)

        if not _coconut_match_check_8:  #693 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #693 (line in Coconut source)
            if TYPE_CHECKING:  #693 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #693 (line in Coconut source)
            if _coconut_match_args_len == 2:  #693 (line in Coconut source)
                if _coconut_match_args[0] is None:  #693 (line in Coconut source)
                    if not _coconut_match_kwargs:  #693 (line in Coconut source)
                        _coconut_match_check_8 = True  #693 (line in Coconut source)
            if _coconut_match_check_8:  #693 (line in Coconut source)

                return None  #693 (line in Coconut source)

        if not _coconut_match_check_8:  #694 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #694 (line in Coconut source)
            if TYPE_CHECKING:  #694 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #694 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #694 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #694 (line in Coconut source)
                x = _coconut_sentinel  #694 (line in Coconut source)
                y = _coconut_sentinel  #694 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #694 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #694 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #694 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_72):  #694 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_72  #694 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_73  #694 (line in Coconut source)
                    if not _coconut_match_kwargs:  #694 (line in Coconut source)
                        _coconut_match_check_8 = True  #694 (line in Coconut source)
            if _coconut_match_check_8:  #694 (line in Coconut source)
                x = _coconut_match_set_name_x  #694 (line in Coconut source)
                y = _coconut_match_set_name_y  #694 (line in Coconut source)
                if len(x) == len(y):  #694 (line in Coconut source)

                    return tuple((mappend(a, b) for a, b in zip(x, y)))  #694 (line in Coconut source)
                else:  #694 (line in Coconut source)
                    _coconut_match_check_8 = False  #694 (line in Coconut source)

        if not _coconut_match_check_8:  #695 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #695 (line in Coconut source)
            if TYPE_CHECKING:  #695 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #695 (line in Coconut source)
            if _coconut_match_args_len == 2:  #695 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_args[0]):  #695 (line in Coconut source)
                    if not _coconut_match_kwargs:  #695 (line in Coconut source)
                        _coconut_match_check_8 = True  #695 (line in Coconut source)
            if _coconut_match_check_8:  #695 (line in Coconut source)

                raise TypeError("mappend: tuples must have the same length")  #696 (line in Coconut source)

        if not _coconut_match_check_8:  #697 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #697 (line in Coconut source)
            if TYPE_CHECKING:  #697 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #697 (line in Coconut source)
            if _coconut_match_args_len == 2:  #697 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (bool, int, float, complex)):  #697 (line in Coconut source)
                    if not _coconut_match_kwargs:  #697 (line in Coconut source)
                        _coconut_match_check_8 = True  #697 (line in Coconut source)
            if _coconut_match_check_8:  #697 (line in Coconut source)

                raise TypeError("numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #698 (line in Coconut source)

        if not _coconut_match_check_8:  #701 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #701 (line in Coconut source)
            if TYPE_CHECKING:  #701 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #701 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #701 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #701 (line in Coconut source)
                x = _coconut_sentinel  #701 (line in Coconut source)
                y = _coconut_sentinel  #701 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #701 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #701 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #701 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_74, (str, bytes, list)):  #701 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_74  #701 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_75  #701 (line in Coconut source)
                    if not _coconut_match_kwargs:  #701 (line in Coconut source)
                        _coconut_match_check_8 = True  #701 (line in Coconut source)
            if _coconut_match_check_8:  #701 (line in Coconut source)
                x = _coconut_match_set_name_x  #701 (line in Coconut source)
                y = _coconut_match_set_name_y  #701 (line in Coconut source)

                return x + y  #701 (line in Coconut source)

        if not _coconut_match_check_8:  #702 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #702 (line in Coconut source)
            if TYPE_CHECKING:  #702 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #702 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #702 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #702 (line in Coconut source)
                x = _coconut_sentinel  #702 (line in Coconut source)
                y = _coconut_sentinel  #702 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #702 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #702 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #702 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_76, (set, frozenset)):  #702 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_76  #702 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_77  #702 (line in Coconut source)
                    if not _coconut_match_kwargs:  #702 (line in Coconut source)
                        _coconut_match_check_8 = True  #702 (line in Coconut source)
            if _coconut_match_check_8:  #702 (line in Coconut source)
                x = _coconut_match_set_name_x  #702 (line in Coconut source)
                y = _coconut_match_set_name_y  #702 (line in Coconut source)

                return x | y  #702 (line in Coconut source)

        if not _coconut_match_check_8:  #703 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #703 (line in Coconut source)
            if TYPE_CHECKING:  #703 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #703 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #703 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #703 (line in Coconut source)
                x = _coconut_sentinel  #703 (line in Coconut source)
                y = _coconut_sentinel  #703 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #703 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #703 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #703 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_78, _Mapping):  #703 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_78  #703 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_79  #703 (line in Coconut source)
                    if not _coconut_match_kwargs:  #703 (line in Coconut source)
                        _coconut_match_check_8 = True  #703 (line in Coconut source)
            if _coconut_match_check_8:  #703 (line in Coconut source)
                x = _coconut_match_set_name_x  #703 (line in Coconut source)
                y = _coconut_match_set_name_y  #703 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, (flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: y.items(), lambda: x.items()))))  #703 (line in Coconut source)

        if not _coconut_match_check_8:  #704 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #704 (line in Coconut source)
            if TYPE_CHECKING:  #704 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #704 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #704 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #704 (line in Coconut source)
                f = _coconut_sentinel  #704 (line in Coconut source)
                g = _coconut_sentinel  #704 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #704 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #704 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #704 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_80):  #704 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_80  #704 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_81  #704 (line in Coconut source)
                    if not _coconut_match_kwargs:  #704 (line in Coconut source)
                        _coconut_match_check_8 = True  #704 (line in Coconut source)
            if _coconut_match_check_8:  #704 (line in Coconut source)
                f = _coconut_match_set_name_f  #704 (line in Coconut source)
                g = _coconut_match_set_name_g  #704 (line in Coconut source)

                return lambda *args, **kwargs: mappend(f(*args, **kwargs), g(*args, **kwargs))  #704 (line in Coconut source)

        if not _coconut_match_check_8:  #705 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #705 (line in Coconut source)
            if TYPE_CHECKING:  #705 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #705 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #705 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #705 (line in Coconut source)
                x = _coconut_sentinel  #705 (line in Coconut source)
                y = _coconut_sentinel  #705 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #705 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #705 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #705 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_82, _Iterator):  #705 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_82  #705 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_83  #705 (line in Coconut source)
                    if not _coconut_match_kwargs:  #705 (line in Coconut source)
                        _coconut_match_check_8 = True  #705 (line in Coconut source)
            if _coconut_match_check_8:  #705 (line in Coconut source)
                x = _coconut_match_set_name_x  #705 (line in Coconut source)
                y = _coconut_match_set_name_y  #705 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #705 (line in Coconut source)

        if not _coconut_match_check_8:  #706 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #706 (line in Coconut source)
            if TYPE_CHECKING:  #706 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #706 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #706 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #706 (line in Coconut source)
                x = _coconut_sentinel  #706 (line in Coconut source)
                y = _coconut_sentinel  #706 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #706 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #706 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #706 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_84, _Iterable):  #706 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_84  #706 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_85  #706 (line in Coconut source)
                    if not _coconut_match_kwargs:  #706 (line in Coconut source)
                        _coconut_match_check_8 = True  #706 (line in Coconut source)
            if _coconut_match_check_8:  #706 (line in Coconut source)
                x = _coconut_match_set_name_x  #706 (line in Coconut source)
                y = _coconut_match_set_name_y  #706 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #706 (line in Coconut source)

        if not _coconut_match_check_8:  #707 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #707 (line in Coconut source)
            if TYPE_CHECKING:  #707 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #707 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #707 (line in Coconut source)
                x = _coconut_sentinel  #707 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #707 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #707 (line in Coconut source)
                if not _coconut_match_kwargs:  #707 (line in Coconut source)
                    _coconut_match_check_8 = True  #707 (line in Coconut source)
            if _coconut_match_check_8:  #707 (line in Coconut source)
                x = _coconut_match_set_name_x  #707 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Semigroup", x)  #707 (line in Coconut source)



        if _coconut_match_check_8 is False:  #689 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mappend:', _coconut_match_args)  #689 (line in Coconut source)




if TYPE_CHECKING:  #710 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #710 (line in Coconut source)
    def mappend(x: _coconut_typevar_A_10, y: _coconut_typevar_A_10) -> _coconut_typevar_A_10:  #710 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #710 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #710 (line in Coconut source)
else:  #710 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #710 (line in Coconut source)
    def mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #710 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #710 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #710 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #710 (line in Coconut source)

        if TYPE_CHECKING:  #710 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #710 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #710 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #710 (line in Coconut source)
        if not _coconut_match_check_9:  #720 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #720 (line in Coconut source)
            if TYPE_CHECKING:  #720 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #720 (line in Coconut source)
                y = _coconut_sentinel  #720 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #720 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[0]  #720 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #720 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_86, Mempty):  #720 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_data_fields(_coconut_match_temp_86, Mempty, 'Mempty', 0)  #720 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_87  #720 (line in Coconut source)
                    if _coconut_match_temp_88 is not None:  #720 (line in Coconut source)
                        if not _coconut_match_kwargs:  #720 (line in Coconut source)
                            _coconut_match_check_9 = True  #720 (line in Coconut source)
            if _coconut_match_check_9:  #720 (line in Coconut source)
                y = _coconut_match_set_name_y  #720 (line in Coconut source)

                return y  #720 (line in Coconut source)

        if not _coconut_match_check_9:  #721 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #721 (line in Coconut source)
            if TYPE_CHECKING:  #721 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #721 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #721 (line in Coconut source)
                x = _coconut_sentinel  #721 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #721 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #721 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[1]  #721 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_89, Mempty):  #721 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_data_fields(_coconut_match_temp_89, Mempty, 'Mempty', 0)  #721 (line in Coconut source)
                    if _coconut_match_temp_90 is not None:  #721 (line in Coconut source)
                        if not _coconut_match_kwargs:  #721 (line in Coconut source)
                            _coconut_match_check_9 = True  #721 (line in Coconut source)
            if _coconut_match_check_9:  #721 (line in Coconut source)
                x = _coconut_match_set_name_x  #721 (line in Coconut source)

                return x  #721 (line in Coconut source)

        if not _coconut_match_check_9:  #722 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #722 (line in Coconut source)
            if TYPE_CHECKING:  #722 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #722 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #722 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #722 (line in Coconut source)
                x = _coconut_sentinel  #722 (line in Coconut source)
                y = _coconut_sentinel  #722 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #722 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #722 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #722 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_91  #722 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_92  #722 (line in Coconut source)
                if not _coconut_match_kwargs:  #722 (line in Coconut source)
                    _coconut_match_check_9 = True  #722 (line in Coconut source)
            if _coconut_match_check_9:  #722 (line in Coconut source)
                x = _coconut_match_set_name_x  #722 (line in Coconut source)
                y = _coconut_match_set_name_y  #722 (line in Coconut source)

                return (lambda rx: _mappend(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #722 (line in Coconut source)



        if _coconut_match_check_9 is False:  #710 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mappend[A]:', _coconut_match_args)  #710 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #725 (line in Coconut source)

def mconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #725 (line in Coconut source)
    """
    mconcat :: Monoid a => [a] -> a
    """  #728 (line in Coconut source)
    return (reduce)(lambda acc, x: mappend(x, acc), reversed(tuple(xs)), mempty)  #729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #725 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #732 (line in Coconut source)

def sconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> _coconut_typevar_A_12:  #732 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #735 (line in Coconut source)
    return reduce(mappend, xs)  #736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #732 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #739 (line in Coconut source)

@_coconut_tco  #739 (line in Coconut source)
def stimes(n: int, x: _coconut_typevar_A_13) -> _coconut_typevar_A_13:  #739 (line in Coconut source)
    """
    stimes :: (Integral b, Semigroup a) => b -> a -> a
    """  #742 (line in Coconut source)
    if n <= 0:  #743 (line in Coconut source)
        raise ValueError("stimes: positive multiplier expected")  #744 (line in Coconut source)
    return _coconut_tail_call_of((sconcat))((x,) * n)  #745 (line in Coconut source)


# Alternative and MonadPlus:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimes)  #739 (line in Coconut source)


if TYPE_CHECKING:  #751 (line in Coconut source)
    @_coconut_tco  #751 (line in Coconut source)
    def _alt(x: T.Any, y: T.Any) -> T.Any:  #751 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #751 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #751 (line in Coconut source)
else:  #751 (line in Coconut source)
    @_coconut_tco  #751 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #752 (line in Coconut source)
    def _alt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #751 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #751 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #751 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #751 (line in Coconut source)

        if TYPE_CHECKING:  #751 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #751 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #751 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #751 (line in Coconut source)
        if not _coconut_match_check_10:  #754 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #754 (line in Coconut source)
            if TYPE_CHECKING:  #754 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #754 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #754 (line in Coconut source)
                x = _coconut_sentinel  #754 (line in Coconut source)
                y = _coconut_sentinel  #754 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #754 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #754 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #754 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_93  #754 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_94  #754 (line in Coconut source)
                if not _coconut_match_kwargs:  #754 (line in Coconut source)
                    _coconut_match_check_10 = True  #754 (line in Coconut source)
            if _coconut_match_check_10:  #754 (line in Coconut source)
                x = _coconut_match_set_name_x  #754 (line in Coconut source)
                y = _coconut_match_set_name_y  #754 (line in Coconut source)
                if (defines)(x, "__alt__"):  #754 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__alt__"))(y)  #754 (line in Coconut source)
                else:  #754 (line in Coconut source)
                    _coconut_match_check_10 = False  #754 (line in Coconut source)

        if not _coconut_match_check_10:  #755 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #755 (line in Coconut source)
            if TYPE_CHECKING:  #755 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #755 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #755 (line in Coconut source)
                y = _coconut_sentinel  #755 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #755 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (Fail, Empty)):  #755 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #755 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_95  #755 (line in Coconut source)
                    if not _coconut_match_kwargs:  #755 (line in Coconut source)
                        _coconut_match_check_10 = True  #755 (line in Coconut source)
            if _coconut_match_check_10:  #755 (line in Coconut source)
                y = _coconut_match_set_name_y  #755 (line in Coconut source)

                return y  #755 (line in Coconut source)

        if not _coconut_match_check_10:  #756 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #756 (line in Coconut source)
            if TYPE_CHECKING:  #756 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #756 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #756 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #756 (line in Coconut source)
                x = _coconut_sentinel  #756 (line in Coconut source)
                y = _coconut_sentinel  #756 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #756 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #756 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #756 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_96, Polymorphic):  #756 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_96  #756 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_97  #756 (line in Coconut source)
                    if not _coconut_match_kwargs:  #756 (line in Coconut source)
                        _coconut_match_check_10 = True  #756 (line in Coconut source)
            if _coconut_match_check_10:  #756 (line in Coconut source)
                x = _coconut_match_set_name_x  #756 (line in Coconut source)
                y = _coconut_match_set_name_y  #756 (line in Coconut source)

                return ByType("<|>", lambda example: alt((asTypeOf)(x, example), (asTypeOf)(y, example)))  #756 (line in Coconut source)

        if not _coconut_match_check_10:  #757 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #757 (line in Coconut source)
            if TYPE_CHECKING:  #757 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #757 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #757 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #757 (line in Coconut source)
                x = _coconut_sentinel  #757 (line in Coconut source)
                y = _coconut_sentinel  #757 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #757 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #757 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #757 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_98, (str, bytes, list, tuple)):  #757 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_98  #757 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_99  #757 (line in Coconut source)
                    if not _coconut_match_kwargs:  #757 (line in Coconut source)
                        _coconut_match_check_10 = True  #757 (line in Coconut source)
            if _coconut_match_check_10:  #757 (line in Coconut source)
                x = _coconut_match_set_name_x  #757 (line in Coconut source)
                y = _coconut_match_set_name_y  #757 (line in Coconut source)

                return x + y  #757 (line in Coconut source)

        if not _coconut_match_check_10:  #758 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #758 (line in Coconut source)
            if TYPE_CHECKING:  #758 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #758 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #758 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #758 (line in Coconut source)
                x = _coconut_sentinel  #758 (line in Coconut source)
                y = _coconut_sentinel  #758 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #758 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #758 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #758 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_100, _Iterator):  #758 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_100  #758 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_101  #758 (line in Coconut source)
                    if not _coconut_match_kwargs:  #758 (line in Coconut source)
                        _coconut_match_check_10 = True  #758 (line in Coconut source)
            if _coconut_match_check_10:  #758 (line in Coconut source)
                x = _coconut_match_set_name_x  #758 (line in Coconut source)
                y = _coconut_match_set_name_y  #758 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #758 (line in Coconut source)

        if not _coconut_match_check_10:  #759 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #759 (line in Coconut source)
            if TYPE_CHECKING:  #759 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #759 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #759 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #759 (line in Coconut source)
                x = _coconut_sentinel  #759 (line in Coconut source)
                y = _coconut_sentinel  #759 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #759 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #759 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #759 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_102, _Iterable):  #759 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_102  #759 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_103  #759 (line in Coconut source)
                    if not _coconut_match_kwargs:  #759 (line in Coconut source)
                        _coconut_match_check_10 = True  #759 (line in Coconut source)
            if _coconut_match_check_10:  #759 (line in Coconut source)
                x = _coconut_match_set_name_x  #759 (line in Coconut source)
                y = _coconut_match_set_name_y  #759 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #759 (line in Coconut source)

        if not _coconut_match_check_10:  #760 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #760 (line in Coconut source)
            if TYPE_CHECKING:  #760 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #760 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #760 (line in Coconut source)
                x = _coconut_sentinel  #760 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #760 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #760 (line in Coconut source)
                if not _coconut_match_kwargs:  #760 (line in Coconut source)
                    _coconut_match_check_10 = True  #760 (line in Coconut source)
            if _coconut_match_check_10:  #760 (line in Coconut source)
                x = _coconut_match_set_name_x  #760 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Alternative", x)  #760 (line in Coconut source)



        if _coconut_match_check_10 is False:  #751 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alt:', _coconut_match_args)  #751 (line in Coconut source)




if TYPE_CHECKING:  #763 (line in Coconut source)
    @_coconut_tco  #763 (line in Coconut source)
    def alt(x: T.Any, y: T.Any) -> T.Any:  #763 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #763 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #763 (line in Coconut source)
else:  #763 (line in Coconut source)
    @_coconut_tco  #763 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #769 (line in Coconut source)
    def alt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #763 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #763 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #763 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #763 (line in Coconut source)
        while True:  #763 (line in Coconut source)

            _coconut_match_check_11 = False  # type: _coconut.bool  #763 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #763 (line in Coconut source)

            if TYPE_CHECKING:  #763 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #763 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #763 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #763 (line in Coconut source)
            if not _coconut_match_check_11:  #771 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #771 (line in Coconut source)
                if TYPE_CHECKING:  #771 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #771 (line in Coconut source)
                    y = _coconut_sentinel  #771 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #771 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_args[0]  #771 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #771 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_104, Empty):  #771 (line in Coconut source)
                        _coconut_match_temp_106 = _coconut_match_data_fields(_coconut_match_temp_104, Empty, 'Empty', 0)  #771 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_105  #771 (line in Coconut source)
                        if _coconut_match_temp_106 is not None:  #771 (line in Coconut source)
                            if not _coconut_match_kwargs:  #771 (line in Coconut source)
                                _coconut_match_check_11 = True  #771 (line in Coconut source)
                if _coconut_match_check_11:  #771 (line in Coconut source)
                    y = _coconut_match_set_name_y  #771 (line in Coconut source)

                    return y  #771 (line in Coconut source)

            if not _coconut_match_check_11:  #772 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #772 (line in Coconut source)
                if TYPE_CHECKING:  #772 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #772 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #772 (line in Coconut source)
                    x = _coconut_sentinel  #772 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #772 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #772 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_args[1]  #772 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_107, Empty):  #772 (line in Coconut source)
                        _coconut_match_temp_108 = _coconut_match_data_fields(_coconut_match_temp_107, Empty, 'Empty', 0)  #772 (line in Coconut source)
                        if _coconut_match_temp_108 is not None:  #772 (line in Coconut source)
                            if not _coconut_match_kwargs:  #772 (line in Coconut source)
                                _coconut_match_check_11 = True  #772 (line in Coconut source)
                if _coconut_match_check_11:  #772 (line in Coconut source)
                    x = _coconut_match_set_name_x  #772 (line in Coconut source)

                    return x  #772 (line in Coconut source)

            if not _coconut_match_check_11:  #773 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #773 (line in Coconut source)
                if TYPE_CHECKING:  #773 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #773 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #773 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #773 (line in Coconut source)
                    x = _coconut_sentinel  #773 (line in Coconut source)
                    y = _coconut_sentinel  #773 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #773 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #773 (line in Coconut source)
                    _coconut_match_temp_110 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #773 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_109, Generalizable):  #773 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_109  #773 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_110  #773 (line in Coconut source)
                        if not _coconut_match_kwargs:  #773 (line in Coconut source)
                            _coconut_match_check_11 = True  #773 (line in Coconut source)
                if _coconut_match_check_11:  #773 (line in Coconut source)
                    x = _coconut_match_set_name_x  #773 (line in Coconut source)
                    y = _coconut_match_set_name_y  #773 (line in Coconut source)

                    try:  #773 (line in Coconut source)
                        _coconut_tre_check_0 = alt is _coconut_recursive_func_1  #773 (line in Coconut source)
                    except _coconut.NameError:  #773 (line in Coconut source)
                        _coconut_tre_check_0 = False  #773 (line in Coconut source)
                    if _coconut_tre_check_0:  #773 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.generalize(), y)  #773 (line in Coconut source)
                        continue  #773 (line in Coconut source)
                    else:  #773 (line in Coconut source)
                        return _coconut_tail_call_of(alt)(x.generalize(), y)  #773 (line in Coconut source)


            if not _coconut_match_check_11:  #774 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #774 (line in Coconut source)
                if TYPE_CHECKING:  #774 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #774 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #774 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #774 (line in Coconut source)
                    x = _coconut_sentinel  #774 (line in Coconut source)
                    y = _coconut_sentinel  #774 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #774 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #774 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #774 (line in Coconut source)
                    if ((isinstance)(_coconut_match_temp_111, Polymorphic)) and ((isinstance)(_coconut_match_temp_112, Generalizable)):  #774 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_111  #774 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_112  #774 (line in Coconut source)
                        if not _coconut_match_kwargs:  #774 (line in Coconut source)
                            _coconut_match_check_11 = True  #774 (line in Coconut source)
                if _coconut_match_check_11:  #774 (line in Coconut source)
                    x = _coconut_match_set_name_x  #774 (line in Coconut source)
                    y = _coconut_match_set_name_y  #774 (line in Coconut source)

                    try:  #774 (line in Coconut source)
                        _coconut_tre_check_0 = alt is _coconut_recursive_func_1  #774 (line in Coconut source)
                    except _coconut.NameError:  #774 (line in Coconut source)
                        _coconut_tre_check_0 = False  #774 (line in Coconut source)
                    if _coconut_tre_check_0:  #774 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x, y.generalize())  #774 (line in Coconut source)
                        continue  #774 (line in Coconut source)
                    else:  #774 (line in Coconut source)
                        return _coconut_tail_call_of(alt)(x, y.generalize())  #774 (line in Coconut source)


            if not _coconut_match_check_11:  #775 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #775 (line in Coconut source)
                if TYPE_CHECKING:  #775 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #775 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #775 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #775 (line in Coconut source)
                    x = _coconut_sentinel  #775 (line in Coconut source)
                    y = _coconut_sentinel  #775 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #775 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #775 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #775 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_113  #775 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_114  #775 (line in Coconut source)
                    if not _coconut_match_kwargs:  #775 (line in Coconut source)
                        _coconut_match_check_11 = True  #775 (line in Coconut source)
                if _coconut_match_check_11:  #775 (line in Coconut source)
                    x = _coconut_match_set_name_x  #775 (line in Coconut source)
                    y = _coconut_match_set_name_y  #775 (line in Coconut source)

                    return (lambda rx: _alt(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #775 (line in Coconut source)



            if _coconut_match_check_11 is False:  #763 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def alt:', _coconut_match_args)  #763 (line in Coconut source)
            return None  #763 (line in Coconut source)

    _coconut_recursive_func_1 = alt  #763 (line in Coconut source)



mplus = alt  #778 (line in Coconut source)

#: mzero :: MonadPlus m => m a
mzero: T.Any = empty  #781 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #781 (line in Coconut source)


@_coconut_tco  #784 (line in Coconut source)
def guard(cond: bool) -> T.Any:  #784 (line in Coconut source)
    """
    guard :: Alternative f => Bool -> f ()
    """  #787 (line in Coconut source)
    if cond:  #788 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #788 (line in Coconut source)
    return empty  #788 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guard)  #784 (line in Coconut source)


@_coconut_tco  #791 (line in Coconut source)
def optional(xs: T.Any) -> T.Any:  #791 (line in Coconut source)
    """
    import Control.Applicative
    optional :: Alternative f => f a -> f (Maybe a)
    """  #795 (line in Coconut source)
    from prelude.base.types import Just  #796 (line in Coconut source)
    from prelude.base.types import nothing  #796 (line in Coconut source)
    return _coconut_tail_call_of((alt))(fmap(Just, xs), pure(nothing))  #797 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #791 (line in Coconut source)


__all__ = ["bot", "Monadic", "Polymorphic", "Pure", "Fail", "Mempty", "Empty", "Deferred", "DeferredBind", "Lift", "LiftIO", "lift", "liftIO", "rebuild", "pure_as", "fail_as", "mempty_as", "empty_as", "mempty", "empty", "pure", "return_", "fail", "asTypeOf", "asActionOf", "SupportsFmap", "fmap", "fmapConst", "fmapFlipped", "fmapConstFlipped", "void", "ap", "liftA", "liftA2", "liftA3", "seqAr", "seqAl", "apFlipped", "SupportsBind", "bind", "bindFrom", "seqM", "join", "kleisli", "kleisliFrom", "liftM", "liftM2", "mappend", "mconcat", "sconcat", "stimes", "alt", "mplus", "mzero", "guard", "optional"]  #800 (line in Coconut source)
