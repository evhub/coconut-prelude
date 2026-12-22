#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x21c16e31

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




def is_expected(x: T.Any) -> bool:  #134 (line in Coconut source)
    """
    Whether x is a Coconut Expected. Each separately compiled Coconut package
    has its own Expected class, so this recognizes any of them by interface.
    """  #138 (line in Coconut source)
    return (isinstance)(x, Expected) or (type(x).__name__ == "Expected" and (hasattr)(x, "and_then") and (hasattr)(x, "result_or_else"))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_expected)  #134 (line in Coconut source)


def _function_value(example: T.Any) -> bool:  #146 (line in Coconut source)
    """Whether example is a function (rather than a type), for the function instances."""  #147 (line in Coconut source)
    return _is_function(example) and not (isinstance)(example, type)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_value)  #146 (line in Coconut source)


def _iterable_like(example: T.Any) -> bool:  #151 (line in Coconut source)
    """Whether example is an iterable or an iterable type, for the list instances."""  #152 (line in Coconut source)
    return (isinstance)(example, _Iterable) or _is_subtype(example, _Iterable)  #153 (line in Coconut source)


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
    The result of fmap or bind on a placeholder that can't be applied until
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
        return Deferred(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #259 (line in Coconut source)


    def __repr__(self) -> str:  #261 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #261 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #261 (line in Coconut source)

class ByType(_coconut.collections.namedtuple("ByType", ('name', 'at')), Polymorphic):  #264 (line in Coconut source)
    """
    A class method's result before its type is known, for methods that the
    prelude looks up with a function: at(example) gives it at a type.
    """  #268 (line in Coconut source)

    __slots__ = ()  #264 (line in Coconut source)
    _coconut_is_data = True  #264 (line in Coconut source)
    __match_args__ = ('name', 'at')  #264 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (name, at,) = _coconut.data_field_getters(2)  #264 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #264 (line in Coconut source)

    @_coconut_tco  #270 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #270 (line in Coconut source)
        return _coconut_tail_call_of(self.at)(example)  #271 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #273 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #274 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #276 (line in Coconut source)
        return Deferred(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #277 (line in Coconut source)


    def __repr__(self) -> str:  #279 (line in Coconut source)
        return "<{_coconut_format_0}>".format(_coconut_format_0=(self.name))  #279 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #279 (line in Coconut source)

class Lift(_coconut.collections.namedtuple("Lift", ('m',)), Polymorphic):  #282 (line in Coconut source)
    """
    lift(m) before it knows what monad transformer it's lifting into;
    resolved using the __lift__ method (see asTypeOf)
    """  #286 (line in Coconut source)

    __slots__ = ()  #282 (line in Coconut source)
    _coconut_is_data = True  #282 (line in Coconut source)
    __match_args__ = ('m',)  #282 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #282 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #282 (line in Coconut source)

    @_coconut_tco  #288 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #288 (line in Coconut source)
        if (defines)(example, "__lift__"):  #289 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__lift__"))(self.m)  #289 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadTrans", example)  #289 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #291 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #292 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #294 (line in Coconut source)
        return Deferred(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #295 (line in Coconut source)


    def __repr__(self) -> str:  #297 (line in Coconut source)
        return "lift(" + repr(self.m) + ")"  #297 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #297 (line in Coconut source)

class LiftIO(_coconut.collections.namedtuple("LiftIO", ('io',)), Polymorphic):  #300 (line in Coconut source)
    """
    liftIO(io) before it knows what monad it's lifting into;
    resolved using the __liftIO__ method (see asTypeOf)
    """  #304 (line in Coconut source)

    __slots__ = ()  #300 (line in Coconut source)
    _coconut_is_data = True  #300 (line in Coconut source)
    __match_args__ = ('io',)  #300 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (io,) = _coconut.data_field_getters(1)  #300 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #300 (line in Coconut source)

    @_coconut_tco  #306 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #306 (line in Coconut source)
        if (defines)(example, "__liftIO__"):  #307 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__liftIO__"))(self.io)  #307 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadIO", example)  #307 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #309 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #310 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #312 (line in Coconut source)
        return Deferred(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #313 (line in Coconut source)


    def __repr__(self) -> str:  #315 (line in Coconut source)
        return "liftIO(" + repr(self.io) + ")"  #315 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #315 (line in Coconut source)

def lift(m: T.Any) -> T.Any:  #318 (line in Coconut source)
    """
    lift :: (MonadTrans t, Monad m) => m a -> t m a
    -- lift is overridden by the static __lift__ method of monad transformers
    """  #322 (line in Coconut source)
    return Lift(m)  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift)  #318 (line in Coconut source)


def liftIO(io: T.Any) -> T.Any:  #326 (line in Coconut source)
    """
    liftIO :: MonadIO m => IO a -> m a
    -- liftIO is overridden by the static __liftIO__ method (which IO and
    --  the monad transformers define)
    """  #331 (line in Coconut source)
    return LiftIO(io)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIO)  #326 (line in Coconut source)


class Mempty(_coconut.collections.namedtuple("Mempty", ()), Polymorphic):  #335 (line in Coconut source)
    """
    mempty before it knows what Monoid it's in;
    resolved using the __mempty__ method (see asTypeOf)
    """  #339 (line in Coconut source)

    __slots__ = ()  #335 (line in Coconut source)
    _coconut_is_data = True  #335 (line in Coconut source)
    __match_args__ = ()  #335 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #335 (line in Coconut source)
    def __eq__(self, other):  #335 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #335 (line in Coconut source)
    def __hash__(self):  #335 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #335 (line in Coconut source)
    if not TYPE_CHECKING:  #335 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #335 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #335 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #335 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #335 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #335 (line in Coconut source)

    @_coconut_tco  #341 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #341 (line in Coconut source)
        return _coconut_tail_call_of(mempty_as)(example)  #342 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> T.Any:  #344 (line in Coconut source)
        return other  #344 (line in Coconut source)


    def __repr__(self) -> str:  #346 (line in Coconut source)
        return "mempty"  #346 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #346 (line in Coconut source)

class Empty(_coconut.collections.namedtuple("Empty", ()), Polymorphic):  #349 (line in Coconut source)
    """
    empty before it knows what Alternative it's in;
    resolved using the __empty__ method (see asTypeOf)
    """  #353 (line in Coconut source)

    __slots__ = ()  #349 (line in Coconut source)
    _coconut_is_data = True  #349 (line in Coconut source)
    __match_args__ = ()  #349 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #349 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #349 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #349 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #349 (line in Coconut source)
    def __eq__(self, other):  #349 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #349 (line in Coconut source)
    def __hash__(self):  #349 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #349 (line in Coconut source)
    if not TYPE_CHECKING:  #349 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #349 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #349 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #349 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #349 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #349 (line in Coconut source)

    @_coconut_tco  #355 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #355 (line in Coconut source)
        return _coconut_tail_call_of(empty_as)(example)  #356 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #358 (line in Coconut source)
        return self  #358 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #360 (line in Coconut source)
        return self  #360 (line in Coconut source)


    def __alt__(self, other: T.Any) -> T.Any:  #362 (line in Coconut source)
        return other  #362 (line in Coconut source)


    def __repr__(self) -> str:  #364 (line in Coconut source)
        return "empty"  #364 (line in Coconut source)


#: mempty :: Monoid a => a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #364 (line in Coconut source)

mempty: T.Any = Mempty()  #368 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #368 (line in Coconut source)

#: empty :: Alternative f => f a
empty: T.Any = Empty()  #371 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #371 (line in Coconut source)


def pure(x: T.Any) -> T.Any:  #374 (line in Coconut source)
    """
    pure :: Applicative f => a -> f a
    -- pure is overridden by the __pure__ method;
    --  until it meets a value of a concrete Applicative,
    --  pure(x) is a placeholder that acts like any Applicative
    """  #380 (line in Coconut source)
    return Pure(x)  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure)  #374 (line in Coconut source)


return_ = pure  #384 (line in Coconut source)


def fail(msg: str) -> T.Any:  #387 (line in Coconut source)
    """
    fail :: MonadFail m => String -> m a
    -- fail is overridden by the __fail__ method
    """  #391 (line in Coconut source)
    return Fail(msg)  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail)  #387 (line in Coconut source)


_RESOLUTION_LIMIT = 8  #395 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def _resolve(x: T.Any, y: T.Any, depth: int=0) -> T.Any:  #398 (line in Coconut source)
    while True:  #398 (line in Coconut source)
        if depth < _RESOLUTION_LIMIT and (isinstance)(x, Polymorphic) and not (isinstance)(y, Polymorphic):  #399 (line in Coconut source)
            try:  #400 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #400 (line in Coconut source)
            except _coconut.NameError:  #400 (line in Coconut source)
                _coconut_tre_check_0 = False  #400 (line in Coconut source)
            if _coconut_tre_check_0:  #400 (line in Coconut source)
                (x, y, depth,) = (x.resolve_as(y), y, depth + 1,)  #400 (line in Coconut source)
                continue  #400 (line in Coconut source)
            else:  #400 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.resolve_as(y), y, depth + 1)  #400 (line in Coconut source)

        if (isinstance)(x, Generalizable) and not (isinstance)(y, type(x)) and (defines)(y, "__lift__"):  #401 (line in Coconut source)
            try:  #402 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #402 (line in Coconut source)
            except _coconut.NameError:  #402 (line in Coconut source)
                _coconut_tre_check_0 = False  #402 (line in Coconut source)
            if _coconut_tre_check_0:  #402 (line in Coconut source)
                (x, y, depth,) = (x.generalize(), y, depth,)  #402 (line in Coconut source)
                continue  #402 (line in Coconut source)
            else:  #402 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.generalize(), y, depth)  #402 (line in Coconut source)

        return x  #403 (line in Coconut source)
        return None  #398 (line in Coconut source)


_coconut_recursive_func_0 = _resolve  #398 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve)  #398 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #406 (line in Coconut source)

@_coconut_tco  #406 (line in Coconut source)
def asTypeOf(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #406 (line in Coconut source)
    """
    asTypeOf :: a -> a -> a
    -- asTypeOf(x, y) is x, but with the placeholders pure(...), fail(...),
    --  mempty, and empty resolved to the type of y
    """  #411 (line in Coconut source)
    return _coconut_tail_call_of(_resolve)(x, y)  #412 (line in Coconut source)


# Functor:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTypeOf)  #406 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #418 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #418 (line in Coconut source)
class SupportsFmap(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #418 (line in Coconut source)
    """Anything with an __fmap__ method."""  #419 (line in Coconut source)
    def __fmap__(self, func: _coconut_typevar_F_0, /) -> _coconut_typevar_R_0:  #420 (line in Coconut source)
        return bot  #420 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #420 (line in Coconut source)

if TYPE_CHECKING:  #423 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #423 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #423 (line in Coconut source)
    _coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #423 (line in Coconut source)
    _coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #423 (line in Coconut source)
    @_coconut.typing.overload  #423 (line in Coconut source)
    @_coconut_tco  #423 (line in Coconut source)
    def fmap(func: _coconut_typevar_F_1, obj: SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #423 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #423 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #423 (line in Coconut source)
    @_coconut.typing.overload  #423 (line in Coconut source)
    @_coconut_tco  #423 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0], obj: SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0], _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #423 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #423 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #423 (line in Coconut source)
    @_coconut.typing.overload  #423 (line in Coconut source)
    @_coconut_tco  #423 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0], obj: _coconut.typing.Sequence[_coconut_typevar_A_2]) -> _coconut.typing.Sequence[_coconut_typevar_B_0]:  #423 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #423 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #423 (line in Coconut source)
    @_coconut.typing.overload  #423 (line in Coconut source)
    @_coconut_tco  #423 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[str], str], obj: str) -> str:  #423 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #423 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #423 (line in Coconut source)
    @_coconut.typing.overload  #423 (line in Coconut source)
    @_coconut_tco  #423 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0], obj: T.Tuple[_coconut_typevar_A_2, ...]) -> T.Tuple[_coconut_typevar_B_0, ...]:  #423 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #423 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #423 (line in Coconut source)
    @_coconut.typing.overload  #423 (line in Coconut source)
    @_coconut_tco  #423 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0], obj: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #423 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #423 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #423 (line in Coconut source)
    @_coconut.typing.overload  #423 (line in Coconut source)
    @_coconut_tco  #423 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0], obj: _coconut.typing.Callable[..., _coconut_typevar_A_2]) -> _coconut.typing.Callable[..., _coconut_typevar_B_0]:  #423 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #423 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #423 (line in Coconut source)
    @_coconut.typing.overload  #423 (line in Coconut source)
    @_coconut_tco  #423 (line in Coconut source)
    def fmap(func: T.Any, obj: T.Any) -> T.Any:  #423 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #423 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #423 (line in Coconut source)
    @_coconut_tco  #423 (line in Coconut source)
    def fmap(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #423 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #423 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #423 (line in Coconut source)
else:  #423 (line in Coconut source)
    @_coconut_tco  #423 (line in Coconut source)
    @_coconut_match_params('0 func, obj')  #428 (line in Coconut source)
    def fmap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #423 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #423 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #423 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #423 (line in Coconut source)

        if TYPE_CHECKING:  #423 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #423 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #423 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #423 (line in Coconut source)
        if not _coconut_match_check_5:  #438 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #438 (line in Coconut source)
            if TYPE_CHECKING:  #438 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #438 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #438 (line in Coconut source)
                func = _coconut_sentinel  #438 (line in Coconut source)
                obj = _coconut_sentinel  #438 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #438 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #438 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #438 (line in Coconut source)
                if (declares)(_coconut_match_temp_41, "__fmap__"):  #438 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_40  #438 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_41  #438 (line in Coconut source)
                    if not _coconut_match_kwargs:  #438 (line in Coconut source)
                        _coconut_match_check_5 = True  #438 (line in Coconut source)
            if _coconut_match_check_5:  #438 (line in Coconut source)
                func = _coconut_match_set_name_func  #438 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #438 (line in Coconut source)

                return _coconut_tail_call_of(method(obj, "__fmap__"))(func)  #438 (line in Coconut source)

        if not _coconut_match_check_5:  #439 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #439 (line in Coconut source)
            if TYPE_CHECKING:  #439 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #439 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #439 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #439 (line in Coconut source)
                func = _coconut_sentinel  #439 (line in Coconut source)
                obj = _coconut_sentinel  #439 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #439 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #439 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #439 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_43):  #439 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_42  #439 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_43  #439 (line in Coconut source)
                    if not _coconut_match_kwargs:  #439 (line in Coconut source)
                        _coconut_match_check_5 = True  #439 (line in Coconut source)
            if _coconut_match_check_5:  #439 (line in Coconut source)
                func = _coconut_match_set_name_func  #439 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #439 (line in Coconut source)
                if not (defines)(obj, "__fmap__"):  #439 (line in Coconut source)
# (a String is a list of Chars, so this gives back a str only for Char results,
                    return _coconut_forward_compose(obj, func)  #439 (line in Coconut source)

#  where Coconut's fmap would join longer strs or raise on anything else)
                else:  #439 (line in Coconut source)
                    _coconut_match_check_5 = False  #439 (line in Coconut source)

        if not _coconut_match_check_5:  #442 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #442 (line in Coconut source)
            if TYPE_CHECKING:  #442 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #442 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #442 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #442 (line in Coconut source)
                func = _coconut_sentinel  #442 (line in Coconut source)
                obj = _coconut_sentinel  #442 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #442 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #442 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #442 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_45, (str, bytes, bytearray)):  #442 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_44  #442 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_45  #442 (line in Coconut source)
                    if not _coconut_match_kwargs:  #442 (line in Coconut source)
                        _coconut_match_check_5 = True  #442 (line in Coconut source)
            if _coconut_match_check_5:  #442 (line in Coconut source)
                func = _coconut_match_set_name_func  #442 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #442 (line in Coconut source)
# (Coconut's fmap maps a Mapping's items and rebuilds it; Haskell's maps its values)
                return _coconut_tail_call_of(rebuild)(obj, map(func, obj))  #442 (line in Coconut source)


        if not _coconut_match_check_5:  #444 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #444 (line in Coconut source)
            if TYPE_CHECKING:  #444 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #444 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #444 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #444 (line in Coconut source)
                func = _coconut_sentinel  #444 (line in Coconut source)
                obj = _coconut_sentinel  #444 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #444 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #444 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #444 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_47, _Mapping):  #444 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_46  #444 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_47  #444 (line in Coconut source)
                    if not _coconut_match_kwargs:  #444 (line in Coconut source)
                        _coconut_match_check_5 = True  #444 (line in Coconut source)
            if _coconut_match_check_5:  #444 (line in Coconut source)
                func = _coconut_match_set_name_func  #444 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #444 (line in Coconut source)
                if not (defines)(obj, "__fmap__"):  #444 (line in Coconut source)

                    if TYPE_CHECKING:  #445 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #445 (line in Coconut source)
                    else:  #445 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #445 (line in Coconut source)
                        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #445 (line in Coconut source)
                            _coconut_match_check_6 = False  #445 (line in Coconut source)
                            if TYPE_CHECKING:  #445 (line in Coconut source)
                                _coconut_match_set_name_k = _coconut_sentinel  #445 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_sentinel  #445 (line in Coconut source)
                                k = _coconut_sentinel  #445 (line in Coconut source)
                                v = _coconut_sentinel  #445 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #445 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #445 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #445 (line in Coconut source)
                                _coconut_match_temp_48 = _coconut_match_args[0]  #445 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_48) == 2):  #445 (line in Coconut source)
                                    _coconut_match_set_name_k = _coconut_match_temp_48[0]  #445 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_48[1]  #445 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #445 (line in Coconut source)
                                        _coconut_match_check_6 = True  #445 (line in Coconut source)
                            if _coconut_match_check_6:  #445 (line in Coconut source)
                                k = _coconut_match_set_name_k  #445 (line in Coconut source)
                                v = _coconut_match_set_name_v  #445 (line in Coconut source)
                            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #445 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, obj `isinstance` _Mapping if not obj `defines` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #445 (line in Coconut source)
                            if _coconut_match_check_6 is False:  #445 (line in Coconut source)
                                raise _coconut_FunctionMatchError('case(func, obj `isinstance` _Mapping if not obj `defines` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)', _coconut_match_args)  #445 (line in Coconut source)
                            return (k, func(v))  #445 (line in Coconut source)

                    return _coconut_tail_call_of(_builtin_fmap)((((lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), obj)  #444 (line in Coconut source)
                else:  #444 (line in Coconut source)
                    _coconut_match_check_5 = False  #444 (line in Coconut source)

        if not _coconut_match_check_5:  #445 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #445 (line in Coconut source)
            if TYPE_CHECKING:  #445 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #445 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #445 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #445 (line in Coconut source)
                func = _coconut_sentinel  #445 (line in Coconut source)
                obj = _coconut_sentinel  #445 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #445 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #445 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #445 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_49  #445 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_50  #445 (line in Coconut source)
                if not _coconut_match_kwargs:  #445 (line in Coconut source)
                    _coconut_match_check_5 = True  #445 (line in Coconut source)
            if _coconut_match_check_5:  #445 (line in Coconut source)
                func = _coconut_match_set_name_func  #445 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #445 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_fmap)(func, obj)  #445 (line in Coconut source)



        if _coconut_match_check_5 is False:  #423 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\fmap[A, B, R, F]:', _coconut_match_args)  #423 (line in Coconut source)




@_coconut_tco  #448 (line in Coconut source)
def fmapConst(x: T.Any, obj: T.Any) -> T.Any:  #448 (line in Coconut source)
    """
    fmapConst :: Functor f => a -> f b -> f a
    fmapConst = (<$)
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(x), obj)  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConst)  #448 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def fmapFlipped(obj: T.Any, func: T.Any) -> T.Any:  #456 (line in Coconut source)
    """
    import Data.Functor
    fmapFlipped :: Functor f => f a -> (a -> b) -> f b
    fmapFlipped = (<&>)
    """  #461 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, obj)  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapFlipped)  #456 (line in Coconut source)


@_coconut_tco  #465 (line in Coconut source)
def fmapConstFlipped(obj: T.Any, x: T.Any) -> T.Any:  #465 (line in Coconut source)
    """
    import Data.Functor
    fmapConstFlipped :: Functor f => f a -> b -> f b
    fmapConstFlipped = ($>)
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)(x, obj)  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConstFlipped)  #465 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def void(obj: T.Any) -> T.Any:  #474 (line in Coconut source)
    """
    import Data.Functor
    void :: Functor f => f a -> f ()
    """  #478 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)((), obj)  #479 (line in Coconut source)


# Applicative:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(void)  #474 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def ap(fs: T.Any, xs: T.Any) -> T.Any:  #485 (line in Coconut source)
    """
    ap :: Applicative f => f (a -> b) -> f a -> f b
    ap = (<*>)
    -- ap is overridden by the __ap__ method;
    --  the default implementation uses bind and fmap
    """  #491 (line in Coconut source)
    resolved_fs = (asTypeOf)(fs, xs)  #492 (line in Coconut source)
    resolved_xs = (asTypeOf)(xs, resolved_fs)  #493 (line in Coconut source)
    if (defines)(resolved_fs, "__ap__"):  #494 (line in Coconut source)
        return _coconut_tail_call_of(method(resolved_fs, "__ap__"))(resolved_xs)  #495 (line in Coconut source)
    return _coconut_tail_call_of((bind))(resolved_fs, (lambda f: fmap(f, resolved_xs)))  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap)  #485 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #499 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #499 (line in Coconut source)

@_coconut_tco  #499 (line in Coconut source)
def liftA(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_1], xs: T.Any) -> T.Any:  #499 (line in Coconut source)
    """
    liftA :: Applicative f => (a -> b) -> f a -> f b
    """  #502 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, xs)  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA)  #499 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #506 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #506 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #506 (line in Coconut source)

@_coconut_tco  #506 (line in Coconut source)
def liftA2(func: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_B_2], _coconut_typevar_C_0], xs: T.Any, ys: T.Any) -> T.Any:  #506 (line in Coconut source)
    """
    liftA2 :: Applicative f => (a -> b -> c) -> f a -> f b -> f c
    -- func should be a two-argument (uncurried) function
    """  #510 (line in Coconut source)
    return _coconut_tail_call_of((ap))(fmap(_coconut_partial(_coconut_partial, func), xs), ys)  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2)  #506 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #514 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #514 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #514 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #514 (line in Coconut source)

@_coconut_tco  #514 (line in Coconut source)
def liftA3(func: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_B_3, _coconut_typevar_C_1], _coconut_typevar_D_0], xs: T.Any, ys: T.Any, zs: T.Any) -> T.Any:  #514 (line in Coconut source)
    """
    liftA3 :: Applicative f => (a -> b -> c -> d) -> f a -> f b -> f c -> f d
    """  #517 (line in Coconut source)
    return _coconut_tail_call_of((ap))((ap)(fmap(lambda x: lambda y: lambda z: func(x, y, z), xs), ys), zs)  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA3)  #514 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def seqAr(xs: T.Any, ys: T.Any) -> T.Any:  #521 (line in Coconut source)
    """
    seqAr :: Applicative f => f a -> f b -> f b
    seqAr = (*>)
    """  #525 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda _, y: y, xs, ys)  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAr)  #521 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def seqAl(xs: T.Any, ys: T.Any) -> T.Any:  #529 (line in Coconut source)
    """
    seqAl :: Applicative f => f a -> f b -> f a
    seqAl = (<*)
    """  #533 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda x, _: x, xs, ys)  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAl)  #529 (line in Coconut source)


@_coconut_tco  #537 (line in Coconut source)
def _apply_to(x: T.Any, f: T.Any) -> T.Any:  #537 (line in Coconut source)
    return _coconut_tail_call_of(f)(x)  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_to)  #537 (line in Coconut source)


@_coconut_tco  #540 (line in Coconut source)
def apFlipped(xs: T.Any, fs: T.Any) -> T.Any:  #540 (line in Coconut source)
    """
    apFlipped :: Applicative f => f a -> f (a -> b) -> f b
    apFlipped = (<**>)
    """  #544 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(_apply_to, xs, fs)  #545 (line in Coconut source)


# Monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apFlipped)  #540 (line in Coconut source)


_coconut_typevar_F_2 = _coconut.typing.TypeVar("_coconut_typevar_F_2", infer_variance=True)  #551 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #551 (line in Coconut source)
class SupportsBind(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_2, _coconut_typevar_R_2]):  #551 (line in Coconut source)
    """Anything with a __bind__ method."""  #552 (line in Coconut source)
    def __bind__(self, func: _coconut_typevar_F_2, /) -> _coconut_typevar_R_2:  #553 (line in Coconut source)
        return bot  #553 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #553 (line in Coconut source)

def _flat_items(m: T.Any, func: T.Any) -> T.Iterator[T.Any]:  #556 (line in Coconut source)
    return (y for x in m for y in (_foldable_items)(((asTypeOf)(func(x), m))))  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat_items)  #556 (line in Coconut source)


@_coconut_tco  #560 (line in Coconut source)
def _foldable_items(xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #560 (line in Coconut source)
    if (defines)(xs, "__toList__"):  #561 (line in Coconut source)
        return _coconut_tail_call_of(method(xs, "__toList__"))()  #561 (line in Coconut source)
    return xs  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldable_items)  #560 (line in Coconut source)


def _is_polymorphic_monad(m: T.Any) -> bool:  #564 (line in Coconut source)
    return (isinstance)(m, Polymorphic) and (defines)(m, "__bind__")  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_polymorphic_monad)  #564 (line in Coconut source)


if TYPE_CHECKING:  #568 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #568 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #568 (line in Coconut source)
    _coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #568 (line in Coconut source)
    _coconut_typevar_F_3 = _coconut.typing.TypeVar("_coconut_typevar_F_3", infer_variance=True)  #568 (line in Coconut source)
    @_coconut.typing.overload  #568 (line in Coconut source)
    @_coconut_tco  #568 (line in Coconut source)
    def bind(m: SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], func: _coconut_typevar_F_3) -> _coconut_typevar_R_3:  #568 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #568 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #568 (line in Coconut source)
    @_coconut.typing.overload  #568 (line in Coconut source)
    @_coconut_tco  #568 (line in Coconut source)
    def bind(m: _coconut.typing.Sequence[_coconut_typevar_A_6], func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut.typing.Sequence[_coconut_typevar_B_4]]) -> _coconut.typing.Sequence[_coconut_typevar_B_4]:  #568 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #568 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #568 (line in Coconut source)
    @_coconut.typing.overload  #568 (line in Coconut source)
    @_coconut_tco  #568 (line in Coconut source)
    def bind(m: T.Tuple[_coconut_typevar_A_6, ...], func: _coconut.typing.Callable[[_coconut_typevar_A_6], T.Tuple[_coconut_typevar_B_4, ...]]) -> T.Tuple[_coconut_typevar_B_4, ...]:  #568 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #568 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #568 (line in Coconut source)
    @_coconut.typing.overload  #568 (line in Coconut source)
    @_coconut_tco  #568 (line in Coconut source)
    def bind(m: T.Any, func: T.Any) -> T.Any:  #568 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #568 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #568 (line in Coconut source)
    @_coconut_tco  #568 (line in Coconut source)
    def bind(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #568 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #568 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #568 (line in Coconut source)
else:  #568 (line in Coconut source)
    @_coconut_tco  #568 (line in Coconut source)
    @_coconut_match_params('0 m, func')  #575 (line in Coconut source)
    def bind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #568 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #568 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #568 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #568 (line in Coconut source)

        if TYPE_CHECKING:  #568 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #568 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #568 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #568 (line in Coconut source)
        if not _coconut_match_check_7:  #580 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #580 (line in Coconut source)
            if TYPE_CHECKING:  #580 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #580 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #580 (line in Coconut source)
                m = _coconut_sentinel  #580 (line in Coconut source)
                func = _coconut_sentinel  #580 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #580 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #580 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #580 (line in Coconut source)
                if (_is_polymorphic_monad)(_coconut_match_temp_51):  #580 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_51  #580 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_52  #580 (line in Coconut source)
                    if not _coconut_match_kwargs:  #580 (line in Coconut source)
                        _coconut_match_check_7 = True  #580 (line in Coconut source)
            if _coconut_match_check_7:  #580 (line in Coconut source)
                m = _coconut_match_set_name_m  #580 (line in Coconut source)
                func = _coconut_match_set_name_func  #580 (line in Coconut source)
# (these resolve func's placeholders themselves, since func might return an
                return _coconut_tail_call_of(method(m, "__bind__"))(func)  #580 (line in Coconut source)

#  action of a monad transformer)

        if not _coconut_match_check_7:  #583 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #583 (line in Coconut source)
            if TYPE_CHECKING:  #583 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #583 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #583 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #583 (line in Coconut source)
                m = _coconut_sentinel  #583 (line in Coconut source)
                func = _coconut_sentinel  #583 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #583 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #583 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #583 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_53, Generalizable):  #583 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_53  #583 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_54  #583 (line in Coconut source)
                    if not _coconut_match_kwargs:  #583 (line in Coconut source)
                        _coconut_match_check_7 = True  #583 (line in Coconut source)
            if _coconut_match_check_7:  #583 (line in Coconut source)
                m = _coconut_match_set_name_m  #583 (line in Coconut source)
                func = _coconut_match_set_name_func  #583 (line in Coconut source)
# (the other cases resolve func's placeholders, like pure(x), against m)
                return _coconut_tail_call_of(m.__bind__)(func)  #583 (line in Coconut source)


        if not _coconut_match_check_7:  #585 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #585 (line in Coconut source)
            if TYPE_CHECKING:  #585 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #585 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #585 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #585 (line in Coconut source)
                m = _coconut_sentinel  #585 (line in Coconut source)
                func = _coconut_sentinel  #585 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #585 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #585 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #585 (line in Coconut source)
                if (defines)(_coconut_match_temp_55, "__bind__"):  #585 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_55  #585 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_56  #585 (line in Coconut source)
                    if not _coconut_match_kwargs:  #585 (line in Coconut source)
                        _coconut_match_check_7 = True  #585 (line in Coconut source)
            if _coconut_match_check_7:  #585 (line in Coconut source)
                m = _coconut_match_set_name_m  #585 (line in Coconut source)
                func = _coconut_match_set_name_func  #585 (line in Coconut source)

                return _coconut_tail_call_of(method(m, "__bind__"))(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)))  #585 (line in Coconut source)

        if not _coconut_match_check_7:  #586 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #586 (line in Coconut source)
            if TYPE_CHECKING:  #586 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #586 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #586 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #586 (line in Coconut source)
                m = _coconut_sentinel  #586 (line in Coconut source)
                func = _coconut_sentinel  #586 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #586 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #586 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #586 (line in Coconut source)
                if (defines)(_coconut_match_temp_57, "__join__"):  #586 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_57  #586 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_58  #586 (line in Coconut source)
                    if not _coconut_match_kwargs:  #586 (line in Coconut source)
                        _coconut_match_check_7 = True  #586 (line in Coconut source)
            if _coconut_match_check_7:  #586 (line in Coconut source)
                m = _coconut_match_set_name_m  #586 (line in Coconut source)
                func = _coconut_match_set_name_func  #586 (line in Coconut source)

                return _coconut_tail_call_of(method(fmap(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)), m), "__join__"))()  #586 (line in Coconut source)

        if not _coconut_match_check_7:  #587 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #587 (line in Coconut source)
            if TYPE_CHECKING:  #587 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #587 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #587 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #587 (line in Coconut source)
                m = _coconut_sentinel  #587 (line in Coconut source)
                func = _coconut_sentinel  #587 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #587 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #587 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #587 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_59):  #587 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_59  #587 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_60  #587 (line in Coconut source)
                    if not _coconut_match_kwargs:  #587 (line in Coconut source)
                        _coconut_match_check_7 = True  #587 (line in Coconut source)
            if _coconut_match_check_7:  #587 (line in Coconut source)
                m = _coconut_match_set_name_m  #587 (line in Coconut source)
                func = _coconut_match_set_name_func  #587 (line in Coconut source)

                return _coconut_tail_call_of(m.and_then)(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)))  #587 (line in Coconut source)

        if not _coconut_match_check_7:  #588 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #588 (line in Coconut source)
            if TYPE_CHECKING:  #588 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #588 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #588 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #588 (line in Coconut source)
                m = _coconut_sentinel  #588 (line in Coconut source)
                func = _coconut_sentinel  #588 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #588 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #588 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #588 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_61):  #588 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_61  #588 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_62  #588 (line in Coconut source)
                    if not _coconut_match_kwargs:  #588 (line in Coconut source)
                        _coconut_match_check_7 = True  #588 (line in Coconut source)
            if _coconut_match_check_7:  #588 (line in Coconut source)
                m = _coconut_match_set_name_m  #588 (line in Coconut source)
                func = _coconut_match_set_name_func  #588 (line in Coconut source)

                return lambda r: func(m(r))(r)  #588 (line in Coconut source)

        if not _coconut_match_check_7:  #589 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #589 (line in Coconut source)
            if TYPE_CHECKING:  #589 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #589 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #589 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #589 (line in Coconut source)
                m = _coconut_sentinel  #589 (line in Coconut source)
                func = _coconut_sentinel  #589 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #589 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #589 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #589 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_63, _Iterator):  #589 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_63  #589 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_64  #589 (line in Coconut source)
                    if not _coconut_match_kwargs:  #589 (line in Coconut source)
                        _coconut_match_check_7 = True  #589 (line in Coconut source)
            if _coconut_match_check_7:  #589 (line in Coconut source)
                m = _coconut_match_set_name_m  #589 (line in Coconut source)
                func = _coconut_match_set_name_func  #589 (line in Coconut source)

                return _coconut_tail_call_of(_flat_items)(m, func)  #589 (line in Coconut source)

        if not _coconut_match_check_7:  #590 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #590 (line in Coconut source)
            if TYPE_CHECKING:  #590 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #590 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #590 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #590 (line in Coconut source)
                m = _coconut_sentinel  #590 (line in Coconut source)
                func = _coconut_sentinel  #590 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #590 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #590 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #590 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_65, _Iterable):  #590 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_65  #590 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_66  #590 (line in Coconut source)
                    if not _coconut_match_kwargs:  #590 (line in Coconut source)
                        _coconut_match_check_7 = True  #590 (line in Coconut source)
            if _coconut_match_check_7:  #590 (line in Coconut source)
                m = _coconut_match_set_name_m  #590 (line in Coconut source)
                func = _coconut_match_set_name_func  #590 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(m, _flat_items(m, func))  #590 (line in Coconut source)

        if not _coconut_match_check_7:  #591 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #591 (line in Coconut source)
            if TYPE_CHECKING:  #591 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #591 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #591 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #591 (line in Coconut source)
                m = _coconut_sentinel  #591 (line in Coconut source)
                func = _coconut_sentinel  #591 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #591 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #591 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #591 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_67  #591 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_68  #591 (line in Coconut source)
                if not _coconut_match_kwargs:  #591 (line in Coconut source)
                    _coconut_match_check_7 = True  #591 (line in Coconut source)
            if _coconut_match_check_7:  #591 (line in Coconut source)
                m = _coconut_match_set_name_m  #591 (line in Coconut source)
                func = _coconut_match_set_name_func  #591 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Monad", m)  #591 (line in Coconut source)



        if _coconut_match_check_7 is False:  #568 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bind[A, B, R, F]:', _coconut_match_args)  #568 (line in Coconut source)




@_coconut_tco  #594 (line in Coconut source)
def bindFrom(func: T.Any, m: T.Any) -> T.Any:  #594 (line in Coconut source)
    """
    bindFrom :: Monad m => (a -> m b) -> m a -> m b
    bindFrom = (=<<)
    """  #598 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, func)  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindFrom)  #594 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #602 (line in Coconut source)

@_coconut_tco  #602 (line in Coconut source)
def seqM(m1: T.Any, m2: _coconut_typevar_M_0) -> _coconut_typevar_M_0:  #602 (line in Coconut source)
    """
    seqM :: Monad m => m a -> m b -> m b
    seqM = (>>)
    """  #606 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda _: m2))  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqM)  #602 (line in Coconut source)


@_coconut_tco  #610 (line in Coconut source)
def join(mm: T.Any) -> T.Any:  #610 (line in Coconut source)
    """
    join :: Monad m => m (m a) -> m a
    -- join is overridden by the __join__ method, if there is one,
    --  and is otherwise bind(mm, id)
    """  #615 (line in Coconut source)
    if (defines)(mm, "__join__") and not (defines)(mm, "__bind__"):  #616 (line in Coconut source)
        return _coconut_tail_call_of(method(mm, "__join__"))()  #616 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mm, ident)  #616 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #610 (line in Coconut source)


def kleisli(f: T.Any, g: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #619 (line in Coconut source)
    """
    kleisli :: Monad m => (a -> m b) -> (b -> m c) -> a -> m c
    kleisli = (>=>)
    """  #623 (line in Coconut source)
    return lambda *args, **kwargs: (bind)(f(*args, **kwargs), g)  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisli)  #619 (line in Coconut source)


@_coconut_tco  #627 (line in Coconut source)
def kleisliFrom(g: T.Any, f: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #627 (line in Coconut source)
    """
    kleisliFrom :: Monad m => (b -> m c) -> (a -> m b) -> a -> m c
    kleisliFrom = (<=<)
    """  #631 (line in Coconut source)
    return _coconut_tail_call_of(kleisli)(f, g)  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisliFrom)  #627 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #635 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #635 (line in Coconut source)

@_coconut_tco  #635 (line in Coconut source)
def liftM(func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut_typevar_B_5], m: T.Any) -> T.Any:  #635 (line in Coconut source)
    """
    liftM :: Monad m => (a1 -> r) -> m a1 -> m r
    """  #638 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda x: pure(func(x))))  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM)  #635 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #642 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #642 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #642 (line in Coconut source)

@_coconut_tco  #642 (line in Coconut source)
def liftM2(func: _coconut.typing.Callable[[_coconut_typevar_A_8, _coconut_typevar_B_6], _coconut_typevar_C_2], m1: T.Any, m2: T.Any) -> T.Any:  #642 (line in Coconut source)
    """
    liftM2 :: Monad m => (a1 -> a2 -> r) -> m a1 -> m a2 -> m r
    """  #645 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda x: (bind)(m2, (lambda y: pure(func(x, y))))))  #646 (line in Coconut source)


# Semigroup and Monoid:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM2)  #642 (line in Coconut source)


if TYPE_CHECKING:  #652 (line in Coconut source)
    @_coconut_tco  #652 (line in Coconut source)
    def _mappend(x: T.Any, y: T.Any) -> T.Any:  #652 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #652 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #652 (line in Coconut source)
else:  #652 (line in Coconut source)
    @_coconut_tco  #652 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #653 (line in Coconut source)
    def _mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #652 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #652 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #652 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #652 (line in Coconut source)

        if TYPE_CHECKING:  #652 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #652 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #652 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #652 (line in Coconut source)
        if not _coconut_match_check_8:  #655 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #655 (line in Coconut source)
            if TYPE_CHECKING:  #655 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #655 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #655 (line in Coconut source)
                x = _coconut_sentinel  #655 (line in Coconut source)
                y = _coconut_sentinel  #655 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #655 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #655 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #655 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_69  #655 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_70  #655 (line in Coconut source)
                if not _coconut_match_kwargs:  #655 (line in Coconut source)
                    _coconut_match_check_8 = True  #655 (line in Coconut source)
            if _coconut_match_check_8:  #655 (line in Coconut source)
                x = _coconut_match_set_name_x  #655 (line in Coconut source)
                y = _coconut_match_set_name_y  #655 (line in Coconut source)
                if (defines)(x, "__mappend__"):  #655 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__mappend__"))(y)  #655 (line in Coconut source)
                else:  #655 (line in Coconut source)
                    _coconut_match_check_8 = False  #655 (line in Coconut source)

        if not _coconut_match_check_8:  #656 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #656 (line in Coconut source)
            if TYPE_CHECKING:  #656 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #656 (line in Coconut source)
            if _coconut_match_args_len == 2:  #656 (line in Coconut source)
                if _coconut_match_args[0] is None:  #656 (line in Coconut source)
                    if not _coconut_match_kwargs:  #656 (line in Coconut source)
                        _coconut_match_check_8 = True  #656 (line in Coconut source)
            if _coconut_match_check_8:  #656 (line in Coconut source)

                return None  #656 (line in Coconut source)

        if not _coconut_match_check_8:  #657 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #657 (line in Coconut source)
            if TYPE_CHECKING:  #657 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #657 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #657 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #657 (line in Coconut source)
                x = _coconut_sentinel  #657 (line in Coconut source)
                y = _coconut_sentinel  #657 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #657 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #657 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #657 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_71):  #657 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_71  #657 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_72  #657 (line in Coconut source)
                    if not _coconut_match_kwargs:  #657 (line in Coconut source)
                        _coconut_match_check_8 = True  #657 (line in Coconut source)
            if _coconut_match_check_8:  #657 (line in Coconut source)
                x = _coconut_match_set_name_x  #657 (line in Coconut source)
                y = _coconut_match_set_name_y  #657 (line in Coconut source)
                if len(x) == len(y):  #657 (line in Coconut source)

                    return tuple((mappend(a, b) for a, b in zip(x, y)))  #657 (line in Coconut source)
                else:  #657 (line in Coconut source)
                    _coconut_match_check_8 = False  #657 (line in Coconut source)

        if not _coconut_match_check_8:  #658 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #658 (line in Coconut source)
            if TYPE_CHECKING:  #658 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #658 (line in Coconut source)
            if _coconut_match_args_len == 2:  #658 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_args[0]):  #658 (line in Coconut source)
                    if not _coconut_match_kwargs:  #658 (line in Coconut source)
                        _coconut_match_check_8 = True  #658 (line in Coconut source)
            if _coconut_match_check_8:  #658 (line in Coconut source)

                raise TypeError("mappend: tuples must have the same length")  #659 (line in Coconut source)

        if not _coconut_match_check_8:  #660 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #660 (line in Coconut source)
            if TYPE_CHECKING:  #660 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #660 (line in Coconut source)
            if _coconut_match_args_len == 2:  #660 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (bool, int, float, complex)):  #660 (line in Coconut source)
                    if not _coconut_match_kwargs:  #660 (line in Coconut source)
                        _coconut_match_check_8 = True  #660 (line in Coconut source)
            if _coconut_match_check_8:  #660 (line in Coconut source)

                raise TypeError("numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #661 (line in Coconut source)

        if not _coconut_match_check_8:  #664 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #664 (line in Coconut source)
            if TYPE_CHECKING:  #664 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #664 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #664 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #664 (line in Coconut source)
                x = _coconut_sentinel  #664 (line in Coconut source)
                y = _coconut_sentinel  #664 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #664 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #664 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #664 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_73, (str, bytes, list)):  #664 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_73  #664 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_74  #664 (line in Coconut source)
                    if not _coconut_match_kwargs:  #664 (line in Coconut source)
                        _coconut_match_check_8 = True  #664 (line in Coconut source)
            if _coconut_match_check_8:  #664 (line in Coconut source)
                x = _coconut_match_set_name_x  #664 (line in Coconut source)
                y = _coconut_match_set_name_y  #664 (line in Coconut source)

                return x + y  #664 (line in Coconut source)

        if not _coconut_match_check_8:  #665 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #665 (line in Coconut source)
            if TYPE_CHECKING:  #665 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #665 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #665 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #665 (line in Coconut source)
                x = _coconut_sentinel  #665 (line in Coconut source)
                y = _coconut_sentinel  #665 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #665 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #665 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #665 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_75, (set, frozenset)):  #665 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_75  #665 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_76  #665 (line in Coconut source)
                    if not _coconut_match_kwargs:  #665 (line in Coconut source)
                        _coconut_match_check_8 = True  #665 (line in Coconut source)
            if _coconut_match_check_8:  #665 (line in Coconut source)
                x = _coconut_match_set_name_x  #665 (line in Coconut source)
                y = _coconut_match_set_name_y  #665 (line in Coconut source)

                return x | y  #665 (line in Coconut source)

        if not _coconut_match_check_8:  #666 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #666 (line in Coconut source)
            if TYPE_CHECKING:  #666 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #666 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #666 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #666 (line in Coconut source)
                x = _coconut_sentinel  #666 (line in Coconut source)
                y = _coconut_sentinel  #666 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #666 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #666 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #666 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_77, _Mapping):  #666 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_77  #666 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_78  #666 (line in Coconut source)
                    if not _coconut_match_kwargs:  #666 (line in Coconut source)
                        _coconut_match_check_8 = True  #666 (line in Coconut source)
            if _coconut_match_check_8:  #666 (line in Coconut source)
                x = _coconut_match_set_name_x  #666 (line in Coconut source)
                y = _coconut_match_set_name_y  #666 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, (flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: y.items(), lambda: x.items()))))  #666 (line in Coconut source)

        if not _coconut_match_check_8:  #667 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #667 (line in Coconut source)
            if TYPE_CHECKING:  #667 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #667 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #667 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #667 (line in Coconut source)
                f = _coconut_sentinel  #667 (line in Coconut source)
                g = _coconut_sentinel  #667 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #667 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #667 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #667 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_79):  #667 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_79  #667 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_80  #667 (line in Coconut source)
                    if not _coconut_match_kwargs:  #667 (line in Coconut source)
                        _coconut_match_check_8 = True  #667 (line in Coconut source)
            if _coconut_match_check_8:  #667 (line in Coconut source)
                f = _coconut_match_set_name_f  #667 (line in Coconut source)
                g = _coconut_match_set_name_g  #667 (line in Coconut source)

                return lambda *args, **kwargs: mappend(f(*args, **kwargs), g(*args, **kwargs))  #667 (line in Coconut source)

        if not _coconut_match_check_8:  #668 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #668 (line in Coconut source)
            if TYPE_CHECKING:  #668 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #668 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #668 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #668 (line in Coconut source)
                x = _coconut_sentinel  #668 (line in Coconut source)
                y = _coconut_sentinel  #668 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #668 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #668 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #668 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_81, _Iterator):  #668 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_81  #668 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_82  #668 (line in Coconut source)
                    if not _coconut_match_kwargs:  #668 (line in Coconut source)
                        _coconut_match_check_8 = True  #668 (line in Coconut source)
            if _coconut_match_check_8:  #668 (line in Coconut source)
                x = _coconut_match_set_name_x  #668 (line in Coconut source)
                y = _coconut_match_set_name_y  #668 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #668 (line in Coconut source)

        if not _coconut_match_check_8:  #669 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #669 (line in Coconut source)
            if TYPE_CHECKING:  #669 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #669 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #669 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #669 (line in Coconut source)
                x = _coconut_sentinel  #669 (line in Coconut source)
                y = _coconut_sentinel  #669 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #669 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #669 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #669 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_83, _Iterable):  #669 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_83  #669 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_84  #669 (line in Coconut source)
                    if not _coconut_match_kwargs:  #669 (line in Coconut source)
                        _coconut_match_check_8 = True  #669 (line in Coconut source)
            if _coconut_match_check_8:  #669 (line in Coconut source)
                x = _coconut_match_set_name_x  #669 (line in Coconut source)
                y = _coconut_match_set_name_y  #669 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #669 (line in Coconut source)

        if not _coconut_match_check_8:  #670 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #670 (line in Coconut source)
            if TYPE_CHECKING:  #670 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #670 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #670 (line in Coconut source)
                x = _coconut_sentinel  #670 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #670 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #670 (line in Coconut source)
                if not _coconut_match_kwargs:  #670 (line in Coconut source)
                    _coconut_match_check_8 = True  #670 (line in Coconut source)
            if _coconut_match_check_8:  #670 (line in Coconut source)
                x = _coconut_match_set_name_x  #670 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Semigroup", x)  #670 (line in Coconut source)



        if _coconut_match_check_8 is False:  #652 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mappend:', _coconut_match_args)  #652 (line in Coconut source)




if TYPE_CHECKING:  #673 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #673 (line in Coconut source)
    def mappend(x: _coconut_typevar_A_9, y: _coconut_typevar_A_9) -> _coconut_typevar_A_9:  #673 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #673 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #673 (line in Coconut source)
else:  #673 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #673 (line in Coconut source)
    def mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #673 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #673 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #673 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #673 (line in Coconut source)

        if TYPE_CHECKING:  #673 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #673 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #673 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #673 (line in Coconut source)
        if not _coconut_match_check_9:  #683 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #683 (line in Coconut source)
            if TYPE_CHECKING:  #683 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #683 (line in Coconut source)
                y = _coconut_sentinel  #683 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #683 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0]  #683 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #683 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_85, Mempty):  #683 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_data_fields(_coconut_match_temp_85, Mempty, 'Mempty', 0)  #683 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_86  #683 (line in Coconut source)
                    if _coconut_match_temp_87 is not None:  #683 (line in Coconut source)
                        if not _coconut_match_kwargs:  #683 (line in Coconut source)
                            _coconut_match_check_9 = True  #683 (line in Coconut source)
            if _coconut_match_check_9:  #683 (line in Coconut source)
                y = _coconut_match_set_name_y  #683 (line in Coconut source)

                return y  #683 (line in Coconut source)

        if not _coconut_match_check_9:  #684 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #684 (line in Coconut source)
            if TYPE_CHECKING:  #684 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #684 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #684 (line in Coconut source)
                x = _coconut_sentinel  #684 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #684 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #684 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1]  #684 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_88, Mempty):  #684 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_data_fields(_coconut_match_temp_88, Mempty, 'Mempty', 0)  #684 (line in Coconut source)
                    if _coconut_match_temp_89 is not None:  #684 (line in Coconut source)
                        if not _coconut_match_kwargs:  #684 (line in Coconut source)
                            _coconut_match_check_9 = True  #684 (line in Coconut source)
            if _coconut_match_check_9:  #684 (line in Coconut source)
                x = _coconut_match_set_name_x  #684 (line in Coconut source)

                return x  #684 (line in Coconut source)

        if not _coconut_match_check_9:  #685 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #685 (line in Coconut source)
            if TYPE_CHECKING:  #685 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #685 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #685 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #685 (line in Coconut source)
                x = _coconut_sentinel  #685 (line in Coconut source)
                y = _coconut_sentinel  #685 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #685 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #685 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #685 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_90  #685 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_91  #685 (line in Coconut source)
                if not _coconut_match_kwargs:  #685 (line in Coconut source)
                    _coconut_match_check_9 = True  #685 (line in Coconut source)
            if _coconut_match_check_9:  #685 (line in Coconut source)
                x = _coconut_match_set_name_x  #685 (line in Coconut source)
                y = _coconut_match_set_name_y  #685 (line in Coconut source)

                return (lambda rx: _mappend(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #685 (line in Coconut source)



        if _coconut_match_check_9 is False:  #673 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mappend[A]:', _coconut_match_args)  #673 (line in Coconut source)




_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #688 (line in Coconut source)

@_coconut_tco  #688 (line in Coconut source)
def mconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut_typevar_A_10:  #688 (line in Coconut source)
    """
    mconcat :: Monoid a => [a] -> a
    """  #691 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: lambda acc, x: mappend(x, acc), 2: mempty}, 3, ())))(reversed(tuple(xs)))  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #688 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #695 (line in Coconut source)

def sconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #695 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #698 (line in Coconut source)
    return reduce(mappend, xs)  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #695 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #702 (line in Coconut source)

@_coconut_tco  #702 (line in Coconut source)
def stimes(n: int, x: _coconut_typevar_A_12) -> _coconut_typevar_A_12:  #702 (line in Coconut source)
    """
    stimes :: (Integral b, Semigroup a) => b -> a -> a
    """  #705 (line in Coconut source)
    if n <= 0:  #706 (line in Coconut source)
        raise ValueError("stimes: positive multiplier expected")  #707 (line in Coconut source)
    return _coconut_tail_call_of((sconcat))((x,) * n)  #708 (line in Coconut source)


# Alternative and MonadPlus:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimes)  #702 (line in Coconut source)


if TYPE_CHECKING:  #714 (line in Coconut source)
    @_coconut_tco  #714 (line in Coconut source)
    def _alt(x: T.Any, y: T.Any) -> T.Any:  #714 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #714 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #714 (line in Coconut source)
else:  #714 (line in Coconut source)
    @_coconut_tco  #714 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #715 (line in Coconut source)
    def _alt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #714 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #714 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #714 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #714 (line in Coconut source)

        if TYPE_CHECKING:  #714 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #714 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #714 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #714 (line in Coconut source)
        if not _coconut_match_check_10:  #717 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #717 (line in Coconut source)
            if TYPE_CHECKING:  #717 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #717 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #717 (line in Coconut source)
                x = _coconut_sentinel  #717 (line in Coconut source)
                y = _coconut_sentinel  #717 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #717 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #717 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #717 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_92  #717 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_93  #717 (line in Coconut source)
                if not _coconut_match_kwargs:  #717 (line in Coconut source)
                    _coconut_match_check_10 = True  #717 (line in Coconut source)
            if _coconut_match_check_10:  #717 (line in Coconut source)
                x = _coconut_match_set_name_x  #717 (line in Coconut source)
                y = _coconut_match_set_name_y  #717 (line in Coconut source)
                if (defines)(x, "__alt__"):  #717 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__alt__"))(y)  #717 (line in Coconut source)
                else:  #717 (line in Coconut source)
                    _coconut_match_check_10 = False  #717 (line in Coconut source)

        if not _coconut_match_check_10:  #718 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #718 (line in Coconut source)
            if TYPE_CHECKING:  #718 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #718 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #718 (line in Coconut source)
                y = _coconut_sentinel  #718 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #718 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (Fail, Empty)):  #718 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #718 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_94  #718 (line in Coconut source)
                    if not _coconut_match_kwargs:  #718 (line in Coconut source)
                        _coconut_match_check_10 = True  #718 (line in Coconut source)
            if _coconut_match_check_10:  #718 (line in Coconut source)
                y = _coconut_match_set_name_y  #718 (line in Coconut source)

                return y  #718 (line in Coconut source)

        if not _coconut_match_check_10:  #719 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #719 (line in Coconut source)
            if TYPE_CHECKING:  #719 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #719 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #719 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #719 (line in Coconut source)
                x = _coconut_sentinel  #719 (line in Coconut source)
                y = _coconut_sentinel  #719 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #719 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #719 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #719 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_95, Polymorphic):  #719 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_95  #719 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_96  #719 (line in Coconut source)
                    if not _coconut_match_kwargs:  #719 (line in Coconut source)
                        _coconut_match_check_10 = True  #719 (line in Coconut source)
            if _coconut_match_check_10:  #719 (line in Coconut source)
                x = _coconut_match_set_name_x  #719 (line in Coconut source)
                y = _coconut_match_set_name_y  #719 (line in Coconut source)

                return ByType("<|>", lambda example: alt((asTypeOf)(x, example), (asTypeOf)(y, example)))  #719 (line in Coconut source)

        if not _coconut_match_check_10:  #720 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #720 (line in Coconut source)
            if TYPE_CHECKING:  #720 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #720 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #720 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #720 (line in Coconut source)
                x = _coconut_sentinel  #720 (line in Coconut source)
                y = _coconut_sentinel  #720 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #720 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #720 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #720 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_97, (str, bytes, list, tuple)):  #720 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_97  #720 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_98  #720 (line in Coconut source)
                    if not _coconut_match_kwargs:  #720 (line in Coconut source)
                        _coconut_match_check_10 = True  #720 (line in Coconut source)
            if _coconut_match_check_10:  #720 (line in Coconut source)
                x = _coconut_match_set_name_x  #720 (line in Coconut source)
                y = _coconut_match_set_name_y  #720 (line in Coconut source)

                return x + y  #720 (line in Coconut source)

        if not _coconut_match_check_10:  #721 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #721 (line in Coconut source)
            if TYPE_CHECKING:  #721 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #721 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #721 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #721 (line in Coconut source)
                x = _coconut_sentinel  #721 (line in Coconut source)
                y = _coconut_sentinel  #721 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #721 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #721 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #721 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_99, _Iterator):  #721 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_99  #721 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_100  #721 (line in Coconut source)
                    if not _coconut_match_kwargs:  #721 (line in Coconut source)
                        _coconut_match_check_10 = True  #721 (line in Coconut source)
            if _coconut_match_check_10:  #721 (line in Coconut source)
                x = _coconut_match_set_name_x  #721 (line in Coconut source)
                y = _coconut_match_set_name_y  #721 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #721 (line in Coconut source)

        if not _coconut_match_check_10:  #722 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #722 (line in Coconut source)
            if TYPE_CHECKING:  #722 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #722 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #722 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #722 (line in Coconut source)
                x = _coconut_sentinel  #722 (line in Coconut source)
                y = _coconut_sentinel  #722 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #722 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #722 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #722 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_101, _Iterable):  #722 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_101  #722 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_102  #722 (line in Coconut source)
                    if not _coconut_match_kwargs:  #722 (line in Coconut source)
                        _coconut_match_check_10 = True  #722 (line in Coconut source)
            if _coconut_match_check_10:  #722 (line in Coconut source)
                x = _coconut_match_set_name_x  #722 (line in Coconut source)
                y = _coconut_match_set_name_y  #722 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #722 (line in Coconut source)

        if not _coconut_match_check_10:  #723 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #723 (line in Coconut source)
            if TYPE_CHECKING:  #723 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #723 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #723 (line in Coconut source)
                x = _coconut_sentinel  #723 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #723 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #723 (line in Coconut source)
                if not _coconut_match_kwargs:  #723 (line in Coconut source)
                    _coconut_match_check_10 = True  #723 (line in Coconut source)
            if _coconut_match_check_10:  #723 (line in Coconut source)
                x = _coconut_match_set_name_x  #723 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Alternative", x)  #723 (line in Coconut source)



        if _coconut_match_check_10 is False:  #714 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alt:', _coconut_match_args)  #714 (line in Coconut source)




if TYPE_CHECKING:  #726 (line in Coconut source)
    def alt(x: T.Any, y: T.Any) -> T.Any:  #726 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #726 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #726 (line in Coconut source)
else:  #726 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #726 (line in Coconut source)
    def alt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #726 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #726 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #726 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #726 (line in Coconut source)

        if TYPE_CHECKING:  #726 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #726 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #726 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #726 (line in Coconut source)
        if not _coconut_match_check_11:  #734 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #734 (line in Coconut source)
            if TYPE_CHECKING:  #734 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #734 (line in Coconut source)
                y = _coconut_sentinel  #734 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #734 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[0]  #734 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #734 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_103, Empty):  #734 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_data_fields(_coconut_match_temp_103, Empty, 'Empty', 0)  #734 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_104  #734 (line in Coconut source)
                    if _coconut_match_temp_105 is not None:  #734 (line in Coconut source)
                        if not _coconut_match_kwargs:  #734 (line in Coconut source)
                            _coconut_match_check_11 = True  #734 (line in Coconut source)
            if _coconut_match_check_11:  #734 (line in Coconut source)
                y = _coconut_match_set_name_y  #734 (line in Coconut source)

                return y  #734 (line in Coconut source)

        if not _coconut_match_check_11:  #735 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #735 (line in Coconut source)
            if TYPE_CHECKING:  #735 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #735 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #735 (line in Coconut source)
                x = _coconut_sentinel  #735 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #735 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #735 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1]  #735 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_106, Empty):  #735 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_data_fields(_coconut_match_temp_106, Empty, 'Empty', 0)  #735 (line in Coconut source)
                    if _coconut_match_temp_107 is not None:  #735 (line in Coconut source)
                        if not _coconut_match_kwargs:  #735 (line in Coconut source)
                            _coconut_match_check_11 = True  #735 (line in Coconut source)
            if _coconut_match_check_11:  #735 (line in Coconut source)
                x = _coconut_match_set_name_x  #735 (line in Coconut source)

                return x  #735 (line in Coconut source)

        if not _coconut_match_check_11:  #736 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #736 (line in Coconut source)
            if TYPE_CHECKING:  #736 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #736 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #736 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #736 (line in Coconut source)
                x = _coconut_sentinel  #736 (line in Coconut source)
                y = _coconut_sentinel  #736 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #736 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #736 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #736 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_108  #736 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_109  #736 (line in Coconut source)
                if not _coconut_match_kwargs:  #736 (line in Coconut source)
                    _coconut_match_check_11 = True  #736 (line in Coconut source)
            if _coconut_match_check_11:  #736 (line in Coconut source)
                x = _coconut_match_set_name_x  #736 (line in Coconut source)
                y = _coconut_match_set_name_y  #736 (line in Coconut source)

                return (lambda rx: _alt(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #736 (line in Coconut source)



        if _coconut_match_check_11 is False:  #726 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def alt:', _coconut_match_args)  #726 (line in Coconut source)




mplus = alt  #739 (line in Coconut source)

#: mzero :: MonadPlus m => m a
mzero: T.Any = empty  #742 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #742 (line in Coconut source)


@_coconut_tco  #745 (line in Coconut source)
def guard(cond: bool) -> T.Any:  #745 (line in Coconut source)
    """
    guard :: Alternative f => Bool -> f ()
    """  #748 (line in Coconut source)
    if cond:  #749 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #749 (line in Coconut source)
    return empty  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guard)  #745 (line in Coconut source)


@_coconut_tco  #752 (line in Coconut source)
def optional(xs: T.Any) -> T.Any:  #752 (line in Coconut source)
    """
    import Control.Applicative
    optional :: Alternative f => f a -> f (Maybe a)
    """  #756 (line in Coconut source)
    from prelude.base.types import Just  #757 (line in Coconut source)
    from prelude.base.types import nothing  #757 (line in Coconut source)
    return _coconut_tail_call_of((alt))(fmap(Just, xs), pure(nothing))  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #752 (line in Coconut source)


__all__ = ["bot", "Monadic", "Polymorphic", "Pure", "Fail", "Mempty", "Empty", "Deferred", "Lift", "LiftIO", "lift", "liftIO", "rebuild", "pure_as", "fail_as", "mempty_as", "empty_as", "mempty", "empty", "pure", "return_", "fail", "asTypeOf", "SupportsFmap", "fmap", "fmapConst", "fmapFlipped", "fmapConstFlipped", "void", "ap", "liftA", "liftA2", "liftA3", "seqAr", "seqAl", "apFlipped", "SupportsBind", "bind", "bindFrom", "seqM", "join", "kleisli", "kleisliFrom", "liftM", "liftM2", "mappend", "mconcat", "sconcat", "stimes", "alt", "mplus", "mzero", "guard", "optional"]  #761 (line in Coconut source)
