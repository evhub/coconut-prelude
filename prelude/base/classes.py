#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x861be66a

# Compiled with Coconut version 3.4.0-post_dev20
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
_coconut_header_info = ('3.4.0-post_dev20', '39', True)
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


@_coconut_tco  #107 (line in Coconut source)
def _is_data(x: T.Any) -> bool:  #107 (line in Coconut source)
    """Whether x is a value of a data type."""  #108 (line in Coconut source)
    if TYPE_CHECKING:  #109 (line in Coconut source)
        return (isinstance)(x, tuple) and not (_is_plain_tuple)(x) and (hasattr)(x, "_fields")  #109 (line in Coconut source)
    else:  #109 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(x, tuple)  #109 (line in Coconut source)
        if not _coconut_tail_operand_0:  #109 (line in Coconut source)
            return _coconut_tail_operand_0  #109 (line in Coconut source)
        if (_is_plain_tuple)(x):  #109 (line in Coconut source)
            return False  #109 (line in Coconut source)
        return _coconut_tail_call_of((hasattr))(x, "_fields")  #109 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_data)  #107 (line in Coconut source)


def _is_function(obj: T.Any) -> bool:  #112 (line in Coconut source)
    """Whether obj should get the function (reader) instances."""  #113 (line in Coconut source)
    return callable(obj) and not (isinstance)(obj, (_Iterable, Polymorphic))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_function)  #112 (line in Coconut source)


def _is_subtype(example: T.Any, classes: _coconut.typing.Union[type, T.Tuple[type, ...]]) -> bool:  #117 (line in Coconut source)
    return (issubclass)(_type_of(example), classes)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subtype)  #117 (line in Coconut source)


if TYPE_CHECKING:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def rebuild(example: T.Any, items: _coconut.typing.Iterable[T.Any]) -> T.Any:  #121 (line in Coconut source)
        """Build a container like example (an instance or a type) holding items."""  #121 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    @_coconut_match_params('0 example, items', {"example": 'T.Any', "items": '_coconut.typing.Iterable[T.Any]', "return": 'T.Any'})  #122 (line in Coconut source)
    def rebuild(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
        """Build a container like example (an instance or a type) holding items."""  #121 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #121 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

        if TYPE_CHECKING:  #121 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #121 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #121 (line in Coconut source)
        if not _coconut_match_check_0:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #125 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #125 (line in Coconut source)
                example = _coconut_sentinel  #125 (line in Coconut source)
                items = _coconut_sentinel  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #125 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #125 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_0  #125 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_1  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                example = _coconut_match_set_name_example  #125 (line in Coconut source)
                items = _coconut_match_set_name_items  #125 (line in Coconut source)
                if _is_subtype(example, str):  #125 (line in Coconut source)

                    chars = tuple(items)  #126 (line in Coconut source)
                    return "".join(chars) if all(((isinstance)(c, str) and len(c) == 1 for c in chars)) else list(chars)  #127 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut_match_check_0 = False  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #128 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #128 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #128 (line in Coconut source)
                example = _coconut_sentinel  #128 (line in Coconut source)
                items = _coconut_sentinel  #128 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #128 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #128 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_2  #128 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_3  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                example = _coconut_match_set_name_example  #128 (line in Coconut source)
                items = _coconut_match_set_name_items  #128 (line in Coconut source)
                if _is_subtype(example, (bytes, bytearray)):  #128 (line in Coconut source)

                    byte_values = tuple(items)  #129 (line in Coconut source)
                    if not all(((isinstance)(b, int) and 0 <= b < 256 for b in byte_values)):  #131 (line in Coconut source)
                        return list(byte_values)  #131 (line in Coconut source)
                    if _is_subtype(example, bytearray):  #132 (line in Coconut source)
                        return _coconut_tail_call_of(bytearray)(byte_values)  #132 (line in Coconut source)
                    return bytes(byte_values)  #133 (line in Coconut source)
                else:  #128 (line in Coconut source)
                    _coconut_match_check_0 = False  #128 (line in Coconut source)

        if not _coconut_match_check_0:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #135 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #135 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #135 (line in Coconut source)
                example = _coconut_sentinel  #135 (line in Coconut source)
                items = _coconut_sentinel  #135 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #135 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #135 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  #135 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_5  #135 (line in Coconut source)
                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                    _coconut_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_match_check_0:  #135 (line in Coconut source)
                example = _coconut_match_set_name_example  #135 (line in Coconut source)
                items = _coconut_match_set_name_items  #135 (line in Coconut source)
                if _is_subtype(example, (range, _MappingView)):  #135 (line in Coconut source)

                    return list(items)  #135 (line in Coconut source)
                else:  #135 (line in Coconut source)
                    _coconut_match_check_0 = False  #135 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #136 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #136 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #136 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  # type: ignore  #136 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  # type: ignore  #136 (line in Coconut source)
                example = _coconut_sentinel  # type: ignore  #136 (line in Coconut source)
                items = _coconut_sentinel  # type: ignore  #136 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  # type: ignore  #136 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  # type: ignore  #136 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  # type: ignore  #136 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_6  # type: ignore  #136 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_7  # type: ignore  #136 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #136 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #136 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #136 (line in Coconut source)
                example = _coconut_match_set_name_example  # type: ignore  #136 (line in Coconut source)
                items = _coconut_match_set_name_items  # type: ignore  #136 (line in Coconut source)
                if _is_subtype(example, _Mapping):  # type: ignore  #136 (line in Coconut source)

                    return _coconut_tail_call_of(_type_of(example))(items)  # type: ignore  #136 (line in Coconut source)
                else:  # type: ignore  #136 (line in Coconut source)
                    _coconut_match_check_0 = False  # type: ignore  #136 (line in Coconut source)

        if not _coconut_match_check_0:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
            if TYPE_CHECKING:  #137 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #137 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #137 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #137 (line in Coconut source)
                example = _coconut_sentinel  #137 (line in Coconut source)
                items = _coconut_sentinel  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #137 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #137 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_8  #137 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_9  #137 (line in Coconut source)
                if not _coconut_match_kwargs:  #137 (line in Coconut source)
                    _coconut_match_check_0 = True  #137 (line in Coconut source)
            if _coconut_match_check_0:  #137 (line in Coconut source)
                example = _coconut_match_set_name_example  #137 (line in Coconut source)
                items = _coconut_match_set_name_items  #137 (line in Coconut source)
                if _is_subtype(example, _Iterator) or not _is_subtype(example, _Iterable):  #137 (line in Coconut source)

                    return iter(tuple(items))  #137 (line in Coconut source)
                else:  #137 (line in Coconut source)
                    _coconut_match_check_0 = False  #137 (line in Coconut source)

        if not _coconut_match_check_0:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #138 (line in Coconut source)
            if TYPE_CHECKING:  #138 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #138 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #138 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #138 (line in Coconut source)
                example = _coconut_sentinel  #138 (line in Coconut source)
                items = _coconut_sentinel  #138 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #138 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #138 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_10  #138 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_11  #138 (line in Coconut source)
                if not _coconut_match_kwargs:  #138 (line in Coconut source)
                    _coconut_match_check_0 = True  #138 (line in Coconut source)
            if _coconut_match_check_0:  #138 (line in Coconut source)
                example = _coconut_match_set_name_example  #138 (line in Coconut source)
                items = _coconut_match_set_name_items  #138 (line in Coconut source)

                return makedata(_type_of(example), *items, fallback_to_init=True)  #138 (line in Coconut source)



        if _coconut_match_check_0 is False:  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rebuild:', _coconut_match_args)  #121 (line in Coconut source)




@_coconut_tco  #141 (line in Coconut source)
def is_expected(x: T.Any) -> bool:  #141 (line in Coconut source)
    """
    Whether x is a Coconut Expected. Each separately compiled Coconut package
    has its own Expected class, so this recognizes any of them by interface.
    """  #145 (line in Coconut source)
    if TYPE_CHECKING:  #146 (line in Coconut source)
        return (isinstance)(x, Expected) or (  #146 (line in Coconut source)
            type(x).__name__ == "Expected"  #147 (line in Coconut source)
            and (hasattr)(x, "and_then") and  #148 (line in Coconut source)
            (hasattr)(x, "result_or_else"))  #149 (line in Coconut source)
    else:  #146 (line in Coconut source)
        _coconut_tail_operand_1 = (isinstance)(x, Expected)  #146 (line in Coconut source)
        if _coconut_tail_operand_1:  #147 (line in Coconut source)
            return _coconut_tail_operand_1  #147 (line in Coconut source)
        _coconut_tail_operand_1 = type(x).__name__ == "Expected"  #147 (line in Coconut source)
        if not _coconut_tail_operand_1:  #148 (line in Coconut source)
            return _coconut_tail_operand_1  #148 (line in Coconut source)
        _coconut_tail_operand_1 = (hasattr)(x, "and_then")  #148 (line in Coconut source)
        if not _coconut_tail_operand_1:  #149 (line in Coconut source)
            return _coconut_tail_operand_1  #149 (line in Coconut source)
        return _coconut_tail_call_of((hasattr))(x, "result_or_else")  #149 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_expected)  #141 (line in Coconut source)


def _function_value(example: T.Any) -> bool:  #153 (line in Coconut source)
    """Whether example is a function (rather than a type), for the function instances."""  #154 (line in Coconut source)
    return _is_function(example) and not (isinstance)(example, type)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_value)  #153 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _iterable_like(example: T.Any) -> bool:  #158 (line in Coconut source)
    """Whether example is an iterable or an iterable type, for the list instances."""  #159 (line in Coconut source)
    if TYPE_CHECKING:  #160 (line in Coconut source)
        return (isinstance)(example, _Iterable) or _is_subtype(example, _Iterable)  #160 (line in Coconut source)
    else:  #160 (line in Coconut source)
        _coconut_tail_operand_2 = (isinstance)(example, _Iterable)  #160 (line in Coconut source)
        if _coconut_tail_operand_2:  #160 (line in Coconut source)
            return _coconut_tail_operand_2  #160 (line in Coconut source)
        return _coconut_tail_call_of(_is_subtype)(example, _Iterable)  #160 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iterable_like)  #158 (line in Coconut source)


if TYPE_CHECKING:  #163 (line in Coconut source)
    @_coconut_tco  #163 (line in Coconut source)
    def pure_as(x: T.Any, example: T.Any) -> T.Any:  #163 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #163 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #163 (line in Coconut source)
else:  #163 (line in Coconut source)
    @_coconut_tco  #163 (line in Coconut source)
    @_coconut_match_params('0 x, example', {"x": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #164 (line in Coconut source)
    def pure_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #163 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #163 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #163 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #163 (line in Coconut source)

        if TYPE_CHECKING:  #163 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #163 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #163 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #163 (line in Coconut source)
        if not _coconut_match_check_1:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #166 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #166 (line in Coconut source)
                x = _coconut_sentinel  #166 (line in Coconut source)
                example = _coconut_sentinel  #166 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #166 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #166 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #166 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_13  #166 (line in Coconut source)
                if not _coconut_match_kwargs:  #166 (line in Coconut source)
                    _coconut_match_check_1 = True  #166 (line in Coconut source)
            if _coconut_match_check_1:  #166 (line in Coconut source)
                x = _coconut_match_set_name_x  #166 (line in Coconut source)
                example = _coconut_match_set_name_example  #166 (line in Coconut source)
                if (defines)(example, "__pure__"):  #166 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__pure__"))(x)  #166 (line in Coconut source)
                else:  #166 (line in Coconut source)
                    _coconut_match_check_1 = False  #166 (line in Coconut source)

        if not _coconut_match_check_1:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #167 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #167 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #167 (line in Coconut source)
                x = _coconut_sentinel  #167 (line in Coconut source)
                example = _coconut_sentinel  #167 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #167 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #167 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_15):  #167 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #167 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_15  #167 (line in Coconut source)
                    if not _coconut_match_kwargs:  #167 (line in Coconut source)
                        _coconut_match_check_1 = True  #167 (line in Coconut source)
            if _coconut_match_check_1:  #167 (line in Coconut source)
                x = _coconut_match_set_name_x  #167 (line in Coconut source)
                example = _coconut_match_set_name_example  #167 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(x)  #167 (line in Coconut source)

        if not _coconut_match_check_1:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #168 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #168 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #168 (line in Coconut source)
                x = _coconut_sentinel  #168 (line in Coconut source)
                example = _coconut_sentinel  #168 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #168 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #168 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #168 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_17  #168 (line in Coconut source)
                if not _coconut_match_kwargs:  #168 (line in Coconut source)
                    _coconut_match_check_1 = True  #168 (line in Coconut source)
            if _coconut_match_check_1:  #168 (line in Coconut source)
                x = _coconut_match_set_name_x  #168 (line in Coconut source)
                example = _coconut_match_set_name_example  #168 (line in Coconut source)
                if example is Expected:  #168 (line in Coconut source)

                    return _coconut_tail_call_of(Expected)(x)  #168 (line in Coconut source)
                else:  #168 (line in Coconut source)
                    _coconut_match_check_1 = False  #168 (line in Coconut source)

        if not _coconut_match_check_1:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #169 (line in Coconut source)
            if TYPE_CHECKING:  #169 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #169 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #169 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #169 (line in Coconut source)
                x = _coconut_sentinel  #169 (line in Coconut source)
                example = _coconut_sentinel  #169 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #169 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #169 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_19):  #169 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #169 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_19  #169 (line in Coconut source)
                    if not _coconut_match_kwargs:  #169 (line in Coconut source)
                        _coconut_match_check_1 = True  #169 (line in Coconut source)
            if _coconut_match_check_1:  #169 (line in Coconut source)
                x = _coconut_match_set_name_x  #169 (line in Coconut source)
                example = _coconut_match_set_name_example  #169 (line in Coconut source)

                return const(x)  #169 (line in Coconut source)

        if not _coconut_match_check_1:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #170 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #170 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #170 (line in Coconut source)
                x = _coconut_sentinel  #170 (line in Coconut source)
                example = _coconut_sentinel  #170 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #170 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #170 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_21):  #170 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #170 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_21  #170 (line in Coconut source)
                    if not _coconut_match_kwargs:  #170 (line in Coconut source)
                        _coconut_match_check_1 = True  #170 (line in Coconut source)
            if _coconut_match_check_1:  #170 (line in Coconut source)
                x = _coconut_match_set_name_x  #170 (line in Coconut source)
                example = _coconut_match_set_name_example  #170 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, (x,))  #170 (line in Coconut source)

        if not _coconut_match_check_1:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #171 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #171 (line in Coconut source)
                example = _coconut_sentinel  #171 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #171 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_22  #171 (line in Coconut source)
                if not _coconut_match_kwargs:  #171 (line in Coconut source)
                    _coconut_match_check_1 = True  #171 (line in Coconut source)
            if _coconut_match_check_1:  #171 (line in Coconut source)
                example = _coconut_match_set_name_example  #171 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Applicative", example)  #171 (line in Coconut source)



        if _coconut_match_check_1 is False:  #163 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pure_as:', _coconut_match_args)  #163 (line in Coconut source)




if TYPE_CHECKING:  #174 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    def fail_as(msg: str, example: T.Any) -> T.Any:  #174 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #174 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #174 (line in Coconut source)
else:  #174 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    @_coconut_match_params('0 msg, example', {"msg": 'str', "example": 'T.Any', "return": 'T.Any'})  #175 (line in Coconut source)
    def fail_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #174 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #174 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

        if TYPE_CHECKING:  #174 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #174 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #174 (line in Coconut source)
        if not _coconut_match_check_2:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #177 (line in Coconut source)
            if TYPE_CHECKING:  #177 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #177 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #177 (line in Coconut source)
                msg = _coconut_sentinel  #177 (line in Coconut source)
                example = _coconut_sentinel  #177 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #177 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #177 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_23  #177 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_24  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                    _coconut_match_check_2 = True  #177 (line in Coconut source)
            if _coconut_match_check_2:  #177 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #177 (line in Coconut source)
                example = _coconut_match_set_name_example  #177 (line in Coconut source)
                if (defines)(example, "__fail__"):  #177 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__fail__"))(msg)  #177 (line in Coconut source)
                else:  #177 (line in Coconut source)
                    _coconut_match_check_2 = False  #177 (line in Coconut source)

        if not _coconut_match_check_2:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #178 (line in Coconut source)
            if TYPE_CHECKING:  #178 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #178 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #178 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #178 (line in Coconut source)
                msg = _coconut_sentinel  #178 (line in Coconut source)
                example = _coconut_sentinel  #178 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #178 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #178 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_26):  #178 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_25  #178 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_26  #178 (line in Coconut source)
                    if not _coconut_match_kwargs:  #178 (line in Coconut source)
                        _coconut_match_check_2 = True  #178 (line in Coconut source)
            if _coconut_match_check_2:  #178 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #178 (line in Coconut source)
                example = _coconut_match_set_name_example  #178 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(error=ValueError(msg))  #178 (line in Coconut source)

        if not _coconut_match_check_2:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
            if TYPE_CHECKING:  #179 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #179 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #179 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #179 (line in Coconut source)
                msg = _coconut_sentinel  #179 (line in Coconut source)
                example = _coconut_sentinel  #179 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #179 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #179 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_27  #179 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_28  #179 (line in Coconut source)
                if not _coconut_match_kwargs:  #179 (line in Coconut source)
                    _coconut_match_check_2 = True  #179 (line in Coconut source)
            if _coconut_match_check_2:  #179 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #179 (line in Coconut source)
                example = _coconut_match_set_name_example  #179 (line in Coconut source)
                if example is Expected:  #179 (line in Coconut source)

                    return _coconut_tail_call_of(Expected)(error=ValueError(msg))  #179 (line in Coconut source)
                else:  #179 (line in Coconut source)
                    _coconut_match_check_2 = False  #179 (line in Coconut source)

        if not _coconut_match_check_2:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
            if TYPE_CHECKING:  #180 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #180 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #180 (line in Coconut source)
                example = _coconut_sentinel  #180 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #180 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_29):  #180 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_29  #180 (line in Coconut source)
                    if not _coconut_match_kwargs:  #180 (line in Coconut source)
                        _coconut_match_check_2 = True  #180 (line in Coconut source)
            if _coconut_match_check_2:  #180 (line in Coconut source)
                example = _coconut_match_set_name_example  #180 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #180 (line in Coconut source)

        if not _coconut_match_check_2:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #181 (line in Coconut source)
            if TYPE_CHECKING:  #181 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #181 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #181 (line in Coconut source)
                msg = _coconut_sentinel  #181 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("msg" not in _coconut_match_kwargs):  #181 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[0]  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_2 = True  #181 (line in Coconut source)
            if _coconut_match_check_2:  #181 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #181 (line in Coconut source)

                raise ValueError(msg)  #182 (line in Coconut source)



        if _coconut_match_check_2 is False:  #174 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fail_as:', _coconut_match_args)  #174 (line in Coconut source)




if TYPE_CHECKING:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def mempty_as(example: T.Any) -> T.Any:  #185 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #185 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #185 (line in Coconut source)
else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #186 (line in Coconut source)
    def mempty_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #185 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        if TYPE_CHECKING:  #185 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #185 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #185 (line in Coconut source)
        if not _coconut_match_check_3:  #188 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
            if TYPE_CHECKING:  #188 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #188 (line in Coconut source)
                example = _coconut_sentinel  #188 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #188 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_30  #188 (line in Coconut source)
                if not _coconut_match_kwargs:  #188 (line in Coconut source)
                    _coconut_match_check_3 = True  #188 (line in Coconut source)
            if _coconut_match_check_3:  #188 (line in Coconut source)
                example = _coconut_match_set_name_example  #188 (line in Coconut source)
                if (defines)(example, "__mempty__"):  #188 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__mempty__"))()  #188 (line in Coconut source)
                else:  #188 (line in Coconut source)
                    _coconut_match_check_3 = False  #188 (line in Coconut source)

        if not _coconut_match_check_3:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
            if TYPE_CHECKING:  #189 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #189 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #189 (line in Coconut source)
                example = _coconut_sentinel  #189 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #189 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_31  #189 (line in Coconut source)
                if not _coconut_match_kwargs:  #189 (line in Coconut source)
                    _coconut_match_check_3 = True  #189 (line in Coconut source)
            if _coconut_match_check_3:  #189 (line in Coconut source)
                example = _coconut_match_set_name_example  #189 (line in Coconut source)
                if example is None or example is type(None):  #189 (line in Coconut source)

                    return None  #189 (line in Coconut source)
                else:  #189 (line in Coconut source)
                    _coconut_match_check_3 = False  #189 (line in Coconut source)

        if not _coconut_match_check_3:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
            if TYPE_CHECKING:  #190 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #190 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #190 (line in Coconut source)
                example = _coconut_sentinel  #190 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #190 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_32  #190 (line in Coconut source)
                if not _coconut_match_kwargs:  #190 (line in Coconut source)
                    _coconut_match_check_3 = True  #190 (line in Coconut source)
            if _coconut_match_check_3:  #190 (line in Coconut source)
                example = _coconut_match_set_name_example  #190 (line in Coconut source)
                if _is_plain_tuple(example) and not (isinstance)(example, type):  #190 (line in Coconut source)

                    return tuple((mempty_as(x) for x in example))  #190 (line in Coconut source)
                else:  #190 (line in Coconut source)
                    _coconut_match_check_3 = False  #190 (line in Coconut source)

        if not _coconut_match_check_3:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #191 (line in Coconut source)
            if TYPE_CHECKING:  #191 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #191 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #191 (line in Coconut source)
                example = _coconut_sentinel  #191 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #191 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_33):  #191 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_33  #191 (line in Coconut source)
                    if not _coconut_match_kwargs:  #191 (line in Coconut source)
                        _coconut_match_check_3 = True  #191 (line in Coconut source)
            if _coconut_match_check_3:  #191 (line in Coconut source)
                example = _coconut_match_set_name_example  #191 (line in Coconut source)

                return const(mempty)  #191 (line in Coconut source)

        if not _coconut_match_check_3:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #192 (line in Coconut source)
            if TYPE_CHECKING:  #192 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #192 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #192 (line in Coconut source)
                example = _coconut_sentinel  #192 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #192 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_34  #192 (line in Coconut source)
                if not _coconut_match_kwargs:  #192 (line in Coconut source)
                    _coconut_match_check_3 = True  #192 (line in Coconut source)
            if _coconut_match_check_3:  #192 (line in Coconut source)
                example = _coconut_match_set_name_example  #192 (line in Coconut source)
                if _is_subtype(example, (bool, int, float, complex)):  #192 (line in Coconut source)

                    raise TypeError(  #193 (line in Coconut source)
                        "numbers have multiple Monoid instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #194 (line in Coconut source)
                else:  #192 (line in Coconut source)
                    _coconut_match_check_3 = False  #192 (line in Coconut source)

        if not _coconut_match_check_3:  #196 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #196 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #196 (line in Coconut source)
                example = _coconut_sentinel  #196 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #196 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_35):  #196 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_35  #196 (line in Coconut source)
                    if not _coconut_match_kwargs:  #196 (line in Coconut source)
                        _coconut_match_check_3 = True  #196 (line in Coconut source)
            if _coconut_match_check_3:  #196 (line in Coconut source)
                example = _coconut_match_set_name_example  #196 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #196 (line in Coconut source)

        if not _coconut_match_check_3:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #197 (line in Coconut source)
            if TYPE_CHECKING:  #197 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #197 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #197 (line in Coconut source)
                example = _coconut_sentinel  #197 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #197 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_36  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  #197 (line in Coconut source)
                    _coconut_match_check_3 = True  #197 (line in Coconut source)
            if _coconut_match_check_3:  #197 (line in Coconut source)
                example = _coconut_match_set_name_example  #197 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Monoid", example)  #197 (line in Coconut source)



        if _coconut_match_check_3 is False:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mempty_as:', _coconut_match_args)  #185 (line in Coconut source)




if TYPE_CHECKING:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def empty_as(example: T.Any) -> T.Any:  #200 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #200 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #200 (line in Coconut source)
else:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #201 (line in Coconut source)
    def empty_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #200 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #200 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #200 (line in Coconut source)

        if TYPE_CHECKING:  #200 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #200 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #200 (line in Coconut source)
        if not _coconut_match_check_4:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
            if TYPE_CHECKING:  #203 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #203 (line in Coconut source)
                example = _coconut_sentinel  #203 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #203 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_37  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_4 = True  #203 (line in Coconut source)
            if _coconut_match_check_4:  #203 (line in Coconut source)
                example = _coconut_match_set_name_example  #203 (line in Coconut source)
                if (defines)(example, "__empty__"):  #203 (line in Coconut source)
# (a monad transformer's: the inner monad's)
                    return _coconut_tail_call_of(method(example, "__empty__"))()  #203 (line in Coconut source)

                else:  #203 (line in Coconut source)
                    _coconut_match_check_4 = False  #203 (line in Coconut source)

        if not _coconut_match_check_4:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #205 (line in Coconut source)
            if TYPE_CHECKING:  #205 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #205 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #205 (line in Coconut source)
                example = _coconut_sentinel  #205 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #205 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_38  #205 (line in Coconut source)
                if not _coconut_match_kwargs:  #205 (line in Coconut source)
                    _coconut_match_check_4 = True  #205 (line in Coconut source)
            if _coconut_match_check_4:  #205 (line in Coconut source)
                example = _coconut_match_set_name_example  #205 (line in Coconut source)
                if (defines)(example, "__controlT__"):  #205 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__controlT__"))(lambda _: empty)  #205 (line in Coconut source)
                else:  #205 (line in Coconut source)
                    _coconut_match_check_4 = False  #205 (line in Coconut source)

        if not _coconut_match_check_4:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #206 (line in Coconut source)
            if TYPE_CHECKING:  #206 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #206 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #206 (line in Coconut source)
                example = _coconut_sentinel  #206 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #206 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_39):  #206 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_39  #206 (line in Coconut source)
                    if not _coconut_match_kwargs:  #206 (line in Coconut source)
                        _coconut_match_check_4 = True  #206 (line in Coconut source)
            if _coconut_match_check_4:  #206 (line in Coconut source)
                example = _coconut_match_set_name_example  #206 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #206 (line in Coconut source)

        if not _coconut_match_check_4:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #207 (line in Coconut source)
            if TYPE_CHECKING:  #207 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #207 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #207 (line in Coconut source)
                example = _coconut_sentinel  #207 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #207 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_40  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_4 = True  #207 (line in Coconut source)
            if _coconut_match_check_4:  #207 (line in Coconut source)
                example = _coconut_match_set_name_example  #207 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Alternative", example)  #207 (line in Coconut source)



        if _coconut_match_check_4 is False:  #200 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def empty_as:', _coconut_match_args)  #200 (line in Coconut source)




class Pure(_coconut.collections.namedtuple("Pure", ('val',)), Polymorphic):  #210 (line in Coconut source)
    """
    pure(x) before it knows what Applicative it's in;
    resolved using the __pure__ method (see asTypeOf)
    """  #214 (line in Coconut source)

    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('val',)  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (val,) = _coconut.data_field_getters(1)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)

    @_coconut_tco  #216 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #216 (line in Coconut source)
        return _coconut_tail_call_of(pure_as)(self.val, example)  #217 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #219 (line in Coconut source)
        return Pure(func(self.val))  #220 (line in Coconut source)


    @_coconut_tco  #222 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #222 (line in Coconut source)
        return _coconut_tail_call_of(func)(self.val)  #223 (line in Coconut source)


    def __call__(self, *args: T.Any, **kwargs: T.Any) -> T.Any:  #225 (line in Coconut source)
        """pure in the function (reader) Applicative ignores its argument"""  #226 (line in Coconut source)
        return self.val  #227 (line in Coconut source)


    def __repr__(self) -> str:  #229 (line in Coconut source)
        return "pure(" + repr(self.val) + ")"  #230 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #230 (line in Coconut source)

class Fail(_coconut.collections.namedtuple("Fail", ('msg',)), Polymorphic):  #233 (line in Coconut source)
    """
    fail(msg) before it knows what MonadFail it's in;
    resolved using the __fail__ method (see asTypeOf)
    """  #237 (line in Coconut source)

    __slots__ = ()  #233 (line in Coconut source)
    _coconut_is_data = True  #233 (line in Coconut source)
    __match_args__ = ('msg',)  #233 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #233 (line in Coconut source)
    def __eq__(self, other):  #233 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #233 (line in Coconut source)
    def __hash__(self):  #233 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #233 (line in Coconut source)
    if not TYPE_CHECKING:  #233 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #233 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #233 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #233 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #233 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #233 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #233 (line in Coconut source)

    @_coconut_tco  #239 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #239 (line in Coconut source)
        return _coconut_tail_call_of(fail_as)(self.msg, example)  #240 (line in Coconut source)


    def __bool__(self) -> bool:  #242 (line in Coconut source)
        return False  #242 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #244 (line in Coconut source)
        return self  #244 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #246 (line in Coconut source)
        return self  #246 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #248 (line in Coconut source)
        return []  #248 (line in Coconut source)


    def __repr__(self) -> str:  #250 (line in Coconut source)
        return "fail(" + repr(self.msg) + ")"  #251 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #251 (line in Coconut source)

class Deferred(_coconut.collections.namedtuple("Deferred", ('inner', 'op')), Polymorphic):  #254 (line in Coconut source)
    """
    The result of fmap, etc., on a placeholder that can't be applied until
    the placeholder's type is known (like lift(m) or liftIO(io)); resolving
    it resolves inner and then applies op.
    """  #259 (line in Coconut source)

    __slots__ = ()  #254 (line in Coconut source)
    _coconut_is_data = True  #254 (line in Coconut source)
    __match_args__ = ('inner', 'op')  #254 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #254 (line in Coconut source)
    def __eq__(self, other):  #254 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #254 (line in Coconut source)
    def __hash__(self):  #254 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #254 (line in Coconut source)
    if not TYPE_CHECKING:  #254 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #254 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #254 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #254 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #254 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, op,) = _coconut.data_field_getters(2)  #254 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #254 (line in Coconut source)

    @_coconut_tco  #261 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #261 (line in Coconut source)
        return _coconut_tail_call_of(self.op)((asTypeOf)(self.inner, example))  #262 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #264 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #265 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #267 (line in Coconut source)
        return DeferredBind(self, func)  #268 (line in Coconut source)


    def __repr__(self) -> str:  #270 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #270 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #270 (line in Coconut source)

class DeferredBind(_coconut.collections.namedtuple("DeferredBind", ('inner', 'func')), Polymorphic):  #273 (line in Coconut source)
    """
    Like Deferred, for bind: what func returns is resolved at the same type
    as inner, so it's clear by then that it's in that monad.
    """  #277 (line in Coconut source)

    __slots__ = ()  #273 (line in Coconut source)
    _coconut_is_data = True  #273 (line in Coconut source)
    __match_args__ = ('inner', 'func')  #273 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #273 (line in Coconut source)
    def __eq__(self, other):  #273 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #273 (line in Coconut source)
    def __hash__(self):  #273 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #273 (line in Coconut source)
    if not TYPE_CHECKING:  #273 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #273 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #273 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #273 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #273 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, func,) = _coconut.data_field_getters(2)  #273 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #273 (line in Coconut source)

    @_coconut_tco  #279 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #279 (line in Coconut source)
        return _coconut_tail_call_of((bind))(((asTypeOf)(self.inner, example)), (_coconut_base_compose(self.func, (_coconut_complex_partial(asTypeOf, {1: example}, 2, ()), 0, False))))  #280 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #282 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #283 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #285 (line in Coconut source)
        return DeferredBind(self, func)  #286 (line in Coconut source)


    def __repr__(self) -> str:  #288 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #288 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #288 (line in Coconut source)

class ByType(_coconut.collections.namedtuple("ByType", ('name', 'at')), Polymorphic):  #291 (line in Coconut source)
    """
    A class method's result before its type is known, for methods that the
    prelude looks up with a function: at(example) gives it at a type.
    """  #295 (line in Coconut source)

    __slots__ = ()  #291 (line in Coconut source)
    _coconut_is_data = True  #291 (line in Coconut source)
    __match_args__ = ('name', 'at')  #291 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #291 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #291 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #291 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #291 (line in Coconut source)
    def __eq__(self, other):  #291 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #291 (line in Coconut source)
    def __hash__(self):  #291 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #291 (line in Coconut source)
    if not TYPE_CHECKING:  #291 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #291 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #291 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #291 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #291 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, at,) = _coconut.data_field_getters(2)  #291 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #291 (line in Coconut source)

    @_coconut_tco  #297 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #297 (line in Coconut source)
        return _coconut_tail_call_of(self.at)(example)  #298 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #300 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #301 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #303 (line in Coconut source)
        return DeferredBind(self, func)  #304 (line in Coconut source)


    def __repr__(self) -> str:  #306 (line in Coconut source)
        return "<{_coconut_format_0}>".format(_coconut_format_0=(self.name))  #306 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #306 (line in Coconut source)

class Lift(_coconut.collections.namedtuple("Lift", ('m',)), Polymorphic):  #309 (line in Coconut source)
    """
    lift(m) before it knows what monad transformer it's lifting into;
    resolved using the __lift__ method (see asTypeOf)
    """  #313 (line in Coconut source)

    __slots__ = ()  #309 (line in Coconut source)
    _coconut_is_data = True  #309 (line in Coconut source)
    __match_args__ = ('m',)  #309 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #309 (line in Coconut source)
    def __eq__(self, other):  #309 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #309 (line in Coconut source)
    def __hash__(self):  #309 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #309 (line in Coconut source)
    if not TYPE_CHECKING:  #309 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #309 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #309 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #309 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #309 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #309 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #309 (line in Coconut source)

    @_coconut_tco  #315 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #315 (line in Coconut source)
        if (defines)(example, "__lift__"):  #316 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__lift__"))(self.m)  #316 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadTrans", example)  #316 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #318 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #319 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #321 (line in Coconut source)
        return DeferredBind(self, func)  #322 (line in Coconut source)


    def __repr__(self) -> str:  #324 (line in Coconut source)
        return "lift(" + repr(self.m) + ")"  #324 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #324 (line in Coconut source)

class LiftIO(_coconut.collections.namedtuple("LiftIO", ('io',)), Polymorphic):  #327 (line in Coconut source)
    """
    liftIO(io) before it knows what monad it's lifting into;
    resolved using the __liftIO__ method (see asTypeOf)
    """  #331 (line in Coconut source)

    __slots__ = ()  #327 (line in Coconut source)
    _coconut_is_data = True  #327 (line in Coconut source)
    __match_args__ = ('io',)  #327 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #327 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #327 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #327 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #327 (line in Coconut source)
    def __eq__(self, other):  #327 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #327 (line in Coconut source)
    def __hash__(self):  #327 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #327 (line in Coconut source)
    if not TYPE_CHECKING:  #327 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #327 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #327 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #327 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #327 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (io,) = _coconut.data_field_getters(1)  #327 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #327 (line in Coconut source)

    @_coconut_tco  #333 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #333 (line in Coconut source)
        if (defines)(example, "__liftIO__"):  #334 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__liftIO__"))(self.io)  #334 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadIO", example)  #334 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #336 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #337 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #339 (line in Coconut source)
        return DeferredBind(self, func)  #340 (line in Coconut source)


    def __repr__(self) -> str:  #342 (line in Coconut source)
        return "liftIO(" + repr(self.io) + ")"  #342 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #342 (line in Coconut source)

def lift(m: T.Any) -> T.Any:  #345 (line in Coconut source)
    """
    lift :: (MonadTrans t, Monad m) => m a -> t m a
    -- lift is overridden by the static __lift__ method of monad transformers
    """  #349 (line in Coconut source)
    return Lift(m)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift)  #345 (line in Coconut source)


def liftIO(io: T.Any) -> T.Any:  #353 (line in Coconut source)
    """
    liftIO :: MonadIO m => IO a -> m a
    -- liftIO is overridden by the static __liftIO__ method (which IO and
    --  the monad transformers define)
    """  #358 (line in Coconut source)
    return LiftIO(io)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIO)  #353 (line in Coconut source)


class Mempty(_coconut.collections.namedtuple("Mempty", ()), Polymorphic):  #362 (line in Coconut source)
    """
    mempty before it knows what Monoid it's in;
    resolved using the __mempty__ method (see asTypeOf)
    """  #366 (line in Coconut source)

    __slots__ = ()  #362 (line in Coconut source)
    _coconut_is_data = True  #362 (line in Coconut source)
    __match_args__ = ()  #362 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #362 (line in Coconut source)
    def __eq__(self, other):  #362 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #362 (line in Coconut source)
    def __hash__(self):  #362 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #362 (line in Coconut source)
    if not TYPE_CHECKING:  #362 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #362 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #362 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #362 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #362 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #362 (line in Coconut source)

    @_coconut_tco  #368 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #368 (line in Coconut source)
        return _coconut_tail_call_of(mempty_as)(example)  #369 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> T.Any:  #371 (line in Coconut source)
        return other  #371 (line in Coconut source)


    def __repr__(self) -> str:  #373 (line in Coconut source)
        return "mempty"  #373 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #373 (line in Coconut source)

class Empty(_coconut.collections.namedtuple("Empty", ()), Polymorphic):  #376 (line in Coconut source)
    """
    empty before it knows what Alternative it's in;
    resolved using the __empty__ method (see asTypeOf)
    """  #380 (line in Coconut source)

    __slots__ = ()  #376 (line in Coconut source)
    _coconut_is_data = True  #376 (line in Coconut source)
    __match_args__ = ()  #376 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #376 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #376 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #376 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #376 (line in Coconut source)
    def __eq__(self, other):  #376 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #376 (line in Coconut source)
    def __hash__(self):  #376 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #376 (line in Coconut source)
    if not TYPE_CHECKING:  #376 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #376 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #376 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #376 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #376 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #376 (line in Coconut source)

    @_coconut_tco  #382 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #382 (line in Coconut source)
        return _coconut_tail_call_of(empty_as)(example)  #383 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #385 (line in Coconut source)
        return self  #385 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #387 (line in Coconut source)
        return self  #387 (line in Coconut source)


    def __alt__(self, other: T.Any) -> T.Any:  #389 (line in Coconut source)
        return other  #389 (line in Coconut source)


    def __repr__(self) -> str:  #391 (line in Coconut source)
        return "empty"  #391 (line in Coconut source)


#: mempty :: Monoid a => a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #391 (line in Coconut source)

mempty: T.Any = Mempty()  #395 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #395 (line in Coconut source)

#: empty :: Alternative f => f a
empty: T.Any = Empty()  #398 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #398 (line in Coconut source)


def pure(x: T.Any) -> T.Any:  #401 (line in Coconut source)
    """
    pure :: Applicative f => a -> f a
    -- pure is overridden by the __pure__ method;
    --  until it meets a value of a concrete Applicative,
    --  pure(x) is a placeholder that acts like any Applicative
    """  #407 (line in Coconut source)
    return Pure(x)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure)  #401 (line in Coconut source)


return_ = pure  #411 (line in Coconut source)


def fail(msg: str) -> T.Any:  #414 (line in Coconut source)
    """
    fail :: MonadFail m => String -> m a
    -- fail is overridden by the __fail__ method
    """  #418 (line in Coconut source)
    return Fail(msg)  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail)  #414 (line in Coconut source)


_RESOLUTION_LIMIT = 8  #422 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def _resolve(x: T.Any, y: T.Any, depth: int=0) -> T.Any:  #425 (line in Coconut source)
    while True:  #425 (line in Coconut source)
        if depth < _RESOLUTION_LIMIT and (isinstance)(x, Polymorphic) and not (isinstance)(y, Polymorphic):  #426 (line in Coconut source)
            try:  #427 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #427 (line in Coconut source)
            except _coconut.NameError:  #427 (line in Coconut source)
                _coconut_tre_check_0 = False  #427 (line in Coconut source)
            if _coconut_tre_check_0:  #427 (line in Coconut source)
                (x, y, depth,) = (x.resolve_as(y), y, depth + 1,)  #427 (line in Coconut source)
                continue  #427 (line in Coconut source)
            else:  #427 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.resolve_as(y), y, depth + 1)  #427 (line in Coconut source)

        if (isinstance)(x, Generalizable) and not (isinstance)(y, type(x)) and (defines)(y, "__lift__"):  #428 (line in Coconut source)
            try:  #429 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #429 (line in Coconut source)
            except _coconut.NameError:  #429 (line in Coconut source)
                _coconut_tre_check_0 = False  #429 (line in Coconut source)
            if _coconut_tre_check_0:  #429 (line in Coconut source)
                (x, y, depth,) = (x.generalize(), y, depth,)  #429 (line in Coconut source)
                continue  #429 (line in Coconut source)
            else:  #429 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.generalize(), y, depth)  #429 (line in Coconut source)

        return x  #430 (line in Coconut source)
        return None  #425 (line in Coconut source)


_coconut_recursive_func_0 = _resolve  #425 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve)  #425 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #433 (line in Coconut source)

@_coconut_tco  #433 (line in Coconut source)
def asTypeOf(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #433 (line in Coconut source)
    """
    asTypeOf :: a -> a -> a
    -- asTypeOf(x, y) is x, but with the placeholders pure(...), fail(...),
    --  mempty, and empty resolved to the type of y
    """  #438 (line in Coconut source)
    return _coconut_tail_call_of(_resolve)(x, y)  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTypeOf)  #433 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #442 (line in Coconut source)

def asActionOf(x: _coconut_typevar_A_2, example: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #442 (line in Coconut source)
    """asTypeOf, for running actions, where it's a mistake if x turns out to be something else."""  #443 (line in Coconut source)
    resolved = (asTypeOf)(x, example)  #444 (line in Coconut source)
    if (isinstance)(resolved, type(example)):  #445 (line in Coconut source)
        return resolved  #446 (line in Coconut source)
    hint = (  #447 (line in Coconut source)
        "an action of the monad inside a transformer needs lift or liftIO" if (defines)(resolved, "__bind__")  #448 (line in Coconut source)
        else (  #449 (line in Coconut source)
            "to make a plain value into an action, use pure(value); if it's the result of an await, await binds "  #450 (line in Coconut source)
            + "tighter than any operator, so put parentheses around all of the action, as in await (m `catch` f)"))  #451 (line in Coconut source)
    raise TypeError("expected an action of {_coconut_format_0}, but got {_coconut_format_1!r} ({_coconut_format_2})".format(_coconut_format_0=(type(example).__name__), _coconut_format_1=(resolved), _coconut_format_2=(hint)))  #454 (line in Coconut source)


# Functor:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asActionOf)  #442 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #460 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #460 (line in Coconut source)
class SupportsFmap(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #460 (line in Coconut source)
    """Anything with an __fmap__ method."""  #461 (line in Coconut source)
    def __fmap__(self, func: _coconut_typevar_F_0, /) -> _coconut_typevar_R_0:  #462 (line in Coconut source)
        return bot  #462 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #462 (line in Coconut source)

if TYPE_CHECKING:  #465 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #465 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #465 (line in Coconut source)
    _coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #465 (line in Coconut source)
    _coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #465 (line in Coconut source)
    @_coconut.typing.overload  #465 (line in Coconut source)
    @_coconut_tco  #465 (line in Coconut source)
    def fmap(func: _coconut_typevar_F_1, obj: SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #465 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #465 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #465 (line in Coconut source)
    @_coconut.typing.overload  #465 (line in Coconut source)
    @_coconut_tco  #465 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #465 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #465 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #465 (line in Coconut source)
    @_coconut.typing.overload  #465 (line in Coconut source)
    @_coconut_tco  #465 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Sequence[_coconut_typevar_A_3]) -> _coconut.typing.Sequence[_coconut_typevar_B_0]:  #465 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #465 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #465 (line in Coconut source)
    @_coconut.typing.overload  #465 (line in Coconut source)
    @_coconut_tco  #465 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[str], str], obj: str) -> str:  #465 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #465 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #465 (line in Coconut source)
    @_coconut.typing.overload  #465 (line in Coconut source)
    @_coconut_tco  #465 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: T.Tuple[_coconut_typevar_A_3, ...]) -> T.Tuple[_coconut_typevar_B_0, ...]:  #465 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #465 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #465 (line in Coconut source)
    @_coconut.typing.overload  #465 (line in Coconut source)
    @_coconut_tco  #465 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #465 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #465 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #465 (line in Coconut source)
    @_coconut.typing.overload  #465 (line in Coconut source)
    @_coconut_tco  #465 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Callable[..., _coconut_typevar_A_3]) -> _coconut.typing.Callable[..., _coconut_typevar_B_0]:  #465 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #465 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #465 (line in Coconut source)
    @_coconut.typing.overload  #465 (line in Coconut source)
    @_coconut_tco  #465 (line in Coconut source)
    def fmap(func: T.Any, obj: T.Any) -> T.Any:  #465 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #465 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #465 (line in Coconut source)
    @_coconut_tco  #465 (line in Coconut source)
    def fmap(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #465 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #465 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #465 (line in Coconut source)
else:  #465 (line in Coconut source)
    @_coconut_tco  #465 (line in Coconut source)
    @_coconut_match_params(('0 func, obj', '1 _coconut_match_arg_0, obj'))  #470 (line in Coconut source)
    def fmap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #465 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #465 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #465 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #465 (line in Coconut source)

        if TYPE_CHECKING:  #465 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #465 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #465 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #465 (line in Coconut source)
        if not _coconut_match_check_5:  #480 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #480 (line in Coconut source)
            if TYPE_CHECKING:  #480 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #480 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #480 (line in Coconut source)
                func = _coconut_sentinel  #480 (line in Coconut source)
                obj = _coconut_sentinel  #480 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #480 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #480 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #480 (line in Coconut source)
                if (declares)(_coconut_match_temp_42, "__fmap__"):  #480 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_41  #480 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_42  #480 (line in Coconut source)
                    if not _coconut_match_kwargs:  #480 (line in Coconut source)
                        _coconut_match_check_5 = True  #480 (line in Coconut source)
            if _coconut_match_check_5:  #480 (line in Coconut source)
                func = _coconut_match_set_name_func  #480 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #480 (line in Coconut source)

                return _coconut_tail_call_of(method(obj, "__fmap__"))(func)  #480 (line in Coconut source)

        if not _coconut_match_check_5:  #481 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #481 (line in Coconut source)
            if TYPE_CHECKING:  #481 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #481 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #481 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #481 (line in Coconut source)
                func = _coconut_sentinel  #481 (line in Coconut source)
                obj = _coconut_sentinel  #481 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #481 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #481 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #481 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_44):  #481 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_43  #481 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_44  #481 (line in Coconut source)
                    if not _coconut_match_kwargs:  #481 (line in Coconut source)
                        _coconut_match_check_5 = True  #481 (line in Coconut source)
            if _coconut_match_check_5:  #481 (line in Coconut source)
                func = _coconut_match_set_name_func  #481 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #481 (line in Coconut source)
                if not (defines)(obj, "__fmap__"):  #481 (line in Coconut source)
# (a String is a list of Chars, so this gives back a str only for Char results,
                    return _coconut_forward_compose(obj, func)  #481 (line in Coconut source)

#  where Coconut's fmap would join longer strs or raise on anything else)
                else:  #481 (line in Coconut source)
                    _coconut_match_check_5 = False  #481 (line in Coconut source)

        if not _coconut_match_check_5:  #484 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #484 (line in Coconut source)
            if TYPE_CHECKING:  #484 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #484 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #484 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #484 (line in Coconut source)
                func = _coconut_sentinel  #484 (line in Coconut source)
                obj = _coconut_sentinel  #484 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #484 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #484 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #484 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_46, (str, bytes, bytearray)):  #484 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_45  #484 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_46  #484 (line in Coconut source)
                    if not _coconut_match_kwargs:  #484 (line in Coconut source)
                        _coconut_match_check_5 = True  #484 (line in Coconut source)
            if _coconut_match_check_5:  #484 (line in Coconut source)
                func = _coconut_match_set_name_func  #484 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #484 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(obj, map(func, obj))  #484 (line in Coconut source)

        if not _coconut_match_check_5:  #485 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #485 (line in Coconut source)
            if TYPE_CHECKING:  #485 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #485 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #485 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_sentinel  #485 (line in Coconut source)
                obj = _coconut_sentinel  #485 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #485 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #485 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_47  #485 (line in Coconut source)
                if not _coconut_match_kwargs:  #485 (line in Coconut source)
                    _coconut_match_check_5 = True  #485 (line in Coconut source)
            if _coconut_match_check_5:  #485 (line in Coconut source)
                _coconut_match_check_5 = False  #485 (line in Coconut source)
                if not _coconut_match_check_5:  #485 (line in Coconut source)
                    if _coconut_match_temp_47 is None:  #485 (line in Coconut source)
                        _coconut_match_check_5 = True  #485 (line in Coconut source)
# (what a dict's keys(), values(), and items() give can't be made from anything else)
                if not _coconut_match_check_5:  #485 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_47, (int, float, complex)):  #485 (line in Coconut source)
                        _coconut_match_check_5 = True  #485 (line in Coconut source)


            if _coconut_match_check_5:  #485 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #485 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Functor", obj)  #485 (line in Coconut source)


        if not _coconut_match_check_5:  #487 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #487 (line in Coconut source)
            if TYPE_CHECKING:  #487 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #487 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #487 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #487 (line in Coconut source)
                func = _coconut_sentinel  #487 (line in Coconut source)
                obj = _coconut_sentinel  #487 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #487 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #487 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #487 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_49, _MappingView):  #487 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_48  #487 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_49  #487 (line in Coconut source)
                    if not _coconut_match_kwargs:  #487 (line in Coconut source)
                        _coconut_match_check_5 = True  #487 (line in Coconut source)
            if _coconut_match_check_5:  #487 (line in Coconut source)
                func = _coconut_match_set_name_func  #487 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #487 (line in Coconut source)
# (Coconut's fmap maps a Mapping's items and rebuilds it; Haskell's maps its values)
                return list(map(func, obj))  #487 (line in Coconut source)


        if not _coconut_match_check_5:  #489 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #489 (line in Coconut source)
            if TYPE_CHECKING:  #489 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #489 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #489 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #489 (line in Coconut source)
                func = _coconut_sentinel  #489 (line in Coconut source)
                obj = _coconut_sentinel  #489 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #489 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #489 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #489 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_51, _Mapping):  #489 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_50  #489 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_51  #489 (line in Coconut source)
                    if not _coconut_match_kwargs:  #489 (line in Coconut source)
                        _coconut_match_check_5 = True  #489 (line in Coconut source)
            if _coconut_match_check_5:  #489 (line in Coconut source)
                func = _coconut_match_set_name_func  #489 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #489 (line in Coconut source)
                if not (defines)(obj, "__fmap__"):  #489 (line in Coconut source)

                    if TYPE_CHECKING:  #490 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #490 (line in Coconut source)
                    else:  #490 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #490 (line in Coconut source)
                        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #490 (line in Coconut source)
                            _coconut_match_check_6 = False  #490 (line in Coconut source)
                            if TYPE_CHECKING:  #490 (line in Coconut source)
                                _coconut_match_set_name_k = _coconut_sentinel  #490 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_sentinel  #490 (line in Coconut source)
                                k = _coconut_sentinel  #490 (line in Coconut source)
                                v = _coconut_sentinel  #490 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #490 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #490 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #490 (line in Coconut source)
                                _coconut_match_temp_52 = _coconut_match_args[0]  #490 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_52) == 2):  #490 (line in Coconut source)
                                    _coconut_match_set_name_k = _coconut_match_temp_52[0]  #490 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_52[1]  #490 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #490 (line in Coconut source)
                                        _coconut_match_check_6 = True  #490 (line in Coconut source)
                            if _coconut_match_check_6:  #490 (line in Coconut source)
                                k = _coconut_match_set_name_k  #490 (line in Coconut source)
                                v = _coconut_match_set_name_v  #490 (line in Coconut source)
                            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #490 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, obj `isinstance` _Mapping if not obj `defines` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #490 (line in Coconut source)
                            if _coconut_match_check_6 is False:  #490 (line in Coconut source)
                                raise _coconut_FunctionMatchError('case(func, obj `isinstance` _Mapping if not obj `defines` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)', _coconut_match_args)  #490 (line in Coconut source)
                            return (k, func(v))  #490 (line in Coconut source)

                    return _coconut_tail_call_of(_builtin_fmap)((((lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), obj)  #489 (line in Coconut source)
                else:  #489 (line in Coconut source)
                    _coconut_match_check_5 = False  #489 (line in Coconut source)

        if not _coconut_match_check_5:  #490 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #490 (line in Coconut source)
            if TYPE_CHECKING:  #490 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #490 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #490 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_sentinel  #490 (line in Coconut source)
                func = _coconut_sentinel  #490 (line in Coconut source)
                obj = _coconut_sentinel  #490 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #490 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #490 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #490 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_53  #490 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_54  #490 (line in Coconut source)
                if not _coconut_match_kwargs:  #490 (line in Coconut source)
                    _coconut_match_check_5 = True  #490 (line in Coconut source)
            if _coconut_match_check_5:  #490 (line in Coconut source)
                func = _coconut_match_set_name_func  #490 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #490 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_fmap)(func, obj)  #490 (line in Coconut source)



        if _coconut_match_check_5 is False:  #465 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\fmap[A, B, R, F]:', _coconut_match_args)  #465 (line in Coconut source)




@_coconut_tco  #493 (line in Coconut source)
def fmapConst(x: T.Any, obj: T.Any) -> T.Any:  #493 (line in Coconut source)
    """
    fmapConst :: Functor f => a -> f b -> f a
    fmapConst = (<$)
    """  #497 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(x), obj)  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConst)  #493 (line in Coconut source)


@_coconut_tco  #501 (line in Coconut source)
def fmapFlipped(obj: T.Any, func: T.Any) -> T.Any:  #501 (line in Coconut source)
    """
    import Data.Functor
    fmapFlipped :: Functor f => f a -> (a -> b) -> f b
    fmapFlipped = (<&>)
    """  #506 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, obj)  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapFlipped)  #501 (line in Coconut source)


@_coconut_tco  #510 (line in Coconut source)
def fmapConstFlipped(obj: T.Any, x: T.Any) -> T.Any:  #510 (line in Coconut source)
    """
    import Data.Functor
    fmapConstFlipped :: Functor f => f a -> b -> f b
    fmapConstFlipped = ($>)
    """  #515 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)(x, obj)  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConstFlipped)  #510 (line in Coconut source)


@_coconut_tco  #519 (line in Coconut source)
def void(obj: T.Any) -> T.Any:  #519 (line in Coconut source)
    """
    import Data.Functor
    void :: Functor f => f a -> f ()
    """  #523 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)((), obj)  #524 (line in Coconut source)


# Applicative:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(void)  #519 (line in Coconut source)


@_coconut_tco  #530 (line in Coconut source)
def ap(fs: T.Any, xs: T.Any) -> T.Any:  #530 (line in Coconut source)
    """
    ap :: Applicative f => f (a -> b) -> f a -> f b
    ap = (<*>)
    -- ap is overridden by the __ap__ method;
    --  the default implementation uses bind and fmap
    """  #536 (line in Coconut source)
    if (isinstance)(fs, Generalizable) and (defines)(fs, "__ap__"):  #537 (line in Coconut source)
        return _coconut_tail_call_of(method(fs, "__ap__"))(xs)  #538 (line in Coconut source)
    if (isinstance)(fs, Generalizable) or (isinstance)(xs, Generalizable):  #539 (line in Coconut source)
# (a placeholder shouldn't resolve to these, since the result might be in a transformer)
        return _coconut_tail_call_of((bind))(fs, (lambda f: fmap(f, xs)))  #541 (line in Coconut source)
    resolved_fs = (asTypeOf)(fs, xs)  #542 (line in Coconut source)
    resolved_xs = (asTypeOf)(xs, resolved_fs)  #543 (line in Coconut source)
    if (defines)(resolved_fs, "__ap__"):  #544 (line in Coconut source)
        return _coconut_tail_call_of(method(resolved_fs, "__ap__"))(resolved_xs)  #545 (line in Coconut source)
    return _coconut_tail_call_of((bind))(resolved_fs, (lambda f: fmap(f, resolved_xs)))  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap)  #530 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #549 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #549 (line in Coconut source)

@_coconut_tco  #549 (line in Coconut source)
def liftA(func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_1], xs: T.Any) -> T.Any:  #549 (line in Coconut source)
    """
    liftA :: Applicative f => (a -> b) -> f a -> f b
    """  #552 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, xs)  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA)  #549 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #556 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #556 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #556 (line in Coconut source)

@_coconut_tco  #556 (line in Coconut source)
def liftA2(func: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_B_2], _coconut_typevar_C_0], xs: T.Any, ys: T.Any) -> T.Any:  #556 (line in Coconut source)
    """
    liftA2 :: Applicative f => (a -> b -> c) -> f a -> f b -> f c
    -- func should be a two-argument (uncurried) function
    """  #560 (line in Coconut source)
    return _coconut_tail_call_of((ap))(fmap(_coconut_partial(_coconut_partial, func), xs), ys)  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2)  #556 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #564 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #564 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #564 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #564 (line in Coconut source)

@_coconut_tco  #564 (line in Coconut source)
def liftA3(func: _coconut.typing.Callable[[_coconut_typevar_A_6, _coconut_typevar_B_3, _coconut_typevar_C_1], _coconut_typevar_D_0], xs: T.Any, ys: T.Any, zs: T.Any) -> T.Any:  #564 (line in Coconut source)
    """
    liftA3 :: Applicative f => (a -> b -> c -> d) -> f a -> f b -> f c -> f d
    """  #567 (line in Coconut source)
    return _coconut_tail_call_of((ap))((ap)(fmap(lambda x: lambda y: lambda z: func(x, y, z), xs), ys), zs)  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA3)  #564 (line in Coconut source)


@_coconut_tco  #571 (line in Coconut source)
def seqAr(xs: T.Any, ys: T.Any) -> T.Any:  #571 (line in Coconut source)
    """
    seqAr :: Applicative f => f a -> f b -> f b
    seqAr = (*>)
    """  #575 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda _, y: y, xs, ys)  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAr)  #571 (line in Coconut source)


@_coconut_tco  #579 (line in Coconut source)
def seqAl(xs: T.Any, ys: T.Any) -> T.Any:  #579 (line in Coconut source)
    """
    seqAl :: Applicative f => f a -> f b -> f a
    seqAl = (<*)
    """  #583 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda x, _: x, xs, ys)  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAl)  #579 (line in Coconut source)


@_coconut_tco  #587 (line in Coconut source)
def _apply_to(x: T.Any, f: T.Any) -> T.Any:  #587 (line in Coconut source)
    return _coconut_tail_call_of(f)(x)  #587 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_to)  #587 (line in Coconut source)


@_coconut_tco  #590 (line in Coconut source)
def apFlipped(xs: T.Any, fs: T.Any) -> T.Any:  #590 (line in Coconut source)
    """
    apFlipped :: Applicative f => f a -> f (a -> b) -> f b
    apFlipped = (<**>)
    """  #594 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(_apply_to, xs, fs)  #595 (line in Coconut source)


# Monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apFlipped)  #590 (line in Coconut source)


_coconut_typevar_F_2 = _coconut.typing.TypeVar("_coconut_typevar_F_2", infer_variance=True)  #601 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #601 (line in Coconut source)
class SupportsBind(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_2, _coconut_typevar_R_2]):  #601 (line in Coconut source)
    """Anything with a __bind__ method."""  #602 (line in Coconut source)
    def __bind__(self, func: _coconut_typevar_F_2, /) -> _coconut_typevar_R_2:  #603 (line in Coconut source)
        return bot  #603 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #603 (line in Coconut source)

def _flat_items(m: T.Any, func: T.Any) -> T.Iterator[T.Any]:  #606 (line in Coconut source)
    return (y for x in m for y in (_foldable_items)(((asTypeOf)(func(x), m))))  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat_items)  #606 (line in Coconut source)


@_coconut_tco  #610 (line in Coconut source)
def _foldable_items(xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #610 (line in Coconut source)
    if (defines)(xs, "__toList__"):  #611 (line in Coconut source)
        return _coconut_tail_call_of(method(xs, "__toList__"))()  #611 (line in Coconut source)
    return xs  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldable_items)  #610 (line in Coconut source)


@_coconut_tco  #614 (line in Coconut source)
def _is_polymorphic_monad(m: T.Any) -> bool:  #614 (line in Coconut source)
    if TYPE_CHECKING:  #615 (line in Coconut source)
        return (isinstance)(m, Polymorphic) and (defines)(m, "__bind__")  #615 (line in Coconut source)
    else:  #615 (line in Coconut source)
        _coconut_tail_operand_3 = (isinstance)(m, Polymorphic)  #615 (line in Coconut source)
        if not _coconut_tail_operand_3:  #615 (line in Coconut source)
            return _coconut_tail_operand_3  #615 (line in Coconut source)
        return _coconut_tail_call_of((defines))(m, "__bind__")  #615 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_polymorphic_monad)  #614 (line in Coconut source)


if TYPE_CHECKING:  #618 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #618 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #618 (line in Coconut source)
    _coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #618 (line in Coconut source)
    _coconut_typevar_F_3 = _coconut.typing.TypeVar("_coconut_typevar_F_3", infer_variance=True)  #618 (line in Coconut source)
    @_coconut.typing.overload  #618 (line in Coconut source)
    @_coconut_tco  #618 (line in Coconut source)
    def bind(m: SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], func: _coconut_typevar_F_3) -> _coconut_typevar_R_3:  #618 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #618 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #618 (line in Coconut source)
    @_coconut.typing.overload  #618 (line in Coconut source)
    @_coconut_tco  #618 (line in Coconut source)
    def bind(m: _coconut.typing.Sequence[_coconut_typevar_A_7], func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut.typing.Sequence[_coconut_typevar_B_4]]) -> _coconut.typing.Sequence[_coconut_typevar_B_4]:  #618 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #618 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #618 (line in Coconut source)
    @_coconut.typing.overload  #618 (line in Coconut source)
    @_coconut_tco  #618 (line in Coconut source)
    def bind(m: T.Tuple[_coconut_typevar_A_7, ...], func: _coconut.typing.Callable[[_coconut_typevar_A_7], T.Tuple[_coconut_typevar_B_4, ...]]) -> T.Tuple[_coconut_typevar_B_4, ...]:  #618 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #618 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #618 (line in Coconut source)
    @_coconut.typing.overload  #618 (line in Coconut source)
    @_coconut_tco  #618 (line in Coconut source)
    def bind(m: T.Any, func: T.Any) -> T.Any:  #618 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #618 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #618 (line in Coconut source)
    @_coconut_tco  #618 (line in Coconut source)
    def bind(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #618 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #618 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #618 (line in Coconut source)
else:  #618 (line in Coconut source)
    @_coconut_tco  #618 (line in Coconut source)
    @_coconut_match_params('0 m, func')  #625 (line in Coconut source)
    def bind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #618 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #618 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #618 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #618 (line in Coconut source)

        if TYPE_CHECKING:  #618 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #618 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #618 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #618 (line in Coconut source)
        if not _coconut_match_check_7:  #630 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #630 (line in Coconut source)
            if TYPE_CHECKING:  #630 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #630 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #630 (line in Coconut source)
                m = _coconut_sentinel  #630 (line in Coconut source)
                func = _coconut_sentinel  #630 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #630 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #630 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #630 (line in Coconut source)
                if (_is_polymorphic_monad)(_coconut_match_temp_55):  #630 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_55  #630 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_56  #630 (line in Coconut source)
                    if not _coconut_match_kwargs:  #630 (line in Coconut source)
                        _coconut_match_check_7 = True  #630 (line in Coconut source)
            if _coconut_match_check_7:  #630 (line in Coconut source)
                m = _coconut_match_set_name_m  #630 (line in Coconut source)
                func = _coconut_match_set_name_func  #630 (line in Coconut source)
# (these resolve func's placeholders themselves, since func might return an
                return _coconut_tail_call_of(method(m, "__bind__"))(func)  #630 (line in Coconut source)

#  action of a monad transformer)

        if not _coconut_match_check_7:  #633 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #633 (line in Coconut source)
            if TYPE_CHECKING:  #633 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #633 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #633 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #633 (line in Coconut source)
                m = _coconut_sentinel  #633 (line in Coconut source)
                func = _coconut_sentinel  #633 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #633 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #633 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #633 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_57, Generalizable):  #633 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_57  #633 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_58  #633 (line in Coconut source)
                    if not _coconut_match_kwargs:  #633 (line in Coconut source)
                        _coconut_match_check_7 = True  #633 (line in Coconut source)
            if _coconut_match_check_7:  #633 (line in Coconut source)
                m = _coconut_match_set_name_m  #633 (line in Coconut source)
                func = _coconut_match_set_name_func  #633 (line in Coconut source)
# (the other cases resolve func's placeholders, like pure(x), against m)
                return _coconut_tail_call_of(m.__bind__)(func)  #633 (line in Coconut source)


        if not _coconut_match_check_7:  #635 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #635 (line in Coconut source)
            if TYPE_CHECKING:  #635 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #635 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #635 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #635 (line in Coconut source)
                m = _coconut_sentinel  #635 (line in Coconut source)
                func = _coconut_sentinel  #635 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #635 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #635 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #635 (line in Coconut source)
                if (defines)(_coconut_match_temp_59, "__bind__"):  #635 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_59  #635 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_60  #635 (line in Coconut source)
                    if not _coconut_match_kwargs:  #635 (line in Coconut source)
                        _coconut_match_check_7 = True  #635 (line in Coconut source)
            if _coconut_match_check_7:  #635 (line in Coconut source)
                m = _coconut_match_set_name_m  #635 (line in Coconut source)
                func = _coconut_match_set_name_func  #635 (line in Coconut source)

                return _coconut_tail_call_of(method(m, "__bind__"))(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)))  #635 (line in Coconut source)

        if not _coconut_match_check_7:  #636 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #636 (line in Coconut source)
            if TYPE_CHECKING:  #636 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #636 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #636 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #636 (line in Coconut source)
                m = _coconut_sentinel  #636 (line in Coconut source)
                func = _coconut_sentinel  #636 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #636 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #636 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #636 (line in Coconut source)
                if (defines)(_coconut_match_temp_61, "__join__"):  #636 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_61  #636 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_62  #636 (line in Coconut source)
                    if not _coconut_match_kwargs:  #636 (line in Coconut source)
                        _coconut_match_check_7 = True  #636 (line in Coconut source)
            if _coconut_match_check_7:  #636 (line in Coconut source)
                m = _coconut_match_set_name_m  #636 (line in Coconut source)
                func = _coconut_match_set_name_func  #636 (line in Coconut source)

                return _coconut_tail_call_of(method(fmap(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)), m), "__join__"))()  #636 (line in Coconut source)

        if not _coconut_match_check_7:  #637 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #637 (line in Coconut source)
            if TYPE_CHECKING:  #637 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #637 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #637 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #637 (line in Coconut source)
                m = _coconut_sentinel  #637 (line in Coconut source)
                func = _coconut_sentinel  #637 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #637 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #637 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #637 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_63):  #637 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_63  #637 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_64  #637 (line in Coconut source)
                    if not _coconut_match_kwargs:  #637 (line in Coconut source)
                        _coconut_match_check_7 = True  #637 (line in Coconut source)
            if _coconut_match_check_7:  #637 (line in Coconut source)
                m = _coconut_match_set_name_m  #637 (line in Coconut source)
                func = _coconut_match_set_name_func  #637 (line in Coconut source)

                return _coconut_tail_call_of(m.and_then)(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)))  #637 (line in Coconut source)

        if not _coconut_match_check_7:  #638 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #638 (line in Coconut source)
            if TYPE_CHECKING:  #638 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #638 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #638 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #638 (line in Coconut source)
                m = _coconut_sentinel  #638 (line in Coconut source)
                func = _coconut_sentinel  #638 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #638 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #638 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #638 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_65):  #638 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_65  #638 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_66  #638 (line in Coconut source)
                    if not _coconut_match_kwargs:  #638 (line in Coconut source)
                        _coconut_match_check_7 = True  #638 (line in Coconut source)
            if _coconut_match_check_7:  #638 (line in Coconut source)
                m = _coconut_match_set_name_m  #638 (line in Coconut source)
                func = _coconut_match_set_name_func  #638 (line in Coconut source)

                return lambda r: func(m(r))(r)  #638 (line in Coconut source)

        if not _coconut_match_check_7:  #639 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #639 (line in Coconut source)
            if TYPE_CHECKING:  #639 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #639 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #639 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #639 (line in Coconut source)
                m = _coconut_sentinel  #639 (line in Coconut source)
                func = _coconut_sentinel  #639 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #639 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #639 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #639 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_67, _Iterator):  #639 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_67  #639 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_68  #639 (line in Coconut source)
                    if not _coconut_match_kwargs:  #639 (line in Coconut source)
                        _coconut_match_check_7 = True  #639 (line in Coconut source)
            if _coconut_match_check_7:  #639 (line in Coconut source)
                m = _coconut_match_set_name_m  #639 (line in Coconut source)
                func = _coconut_match_set_name_func  #639 (line in Coconut source)

                return _coconut_tail_call_of(_flat_items)(m, func)  #639 (line in Coconut source)

        if not _coconut_match_check_7:  #640 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #640 (line in Coconut source)
            if TYPE_CHECKING:  #640 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #640 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #640 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #640 (line in Coconut source)
                m = _coconut_sentinel  #640 (line in Coconut source)
                func = _coconut_sentinel  #640 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #640 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #640 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #640 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_69, _Iterable):  #640 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_69  #640 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_70  #640 (line in Coconut source)
                    if not _coconut_match_kwargs:  #640 (line in Coconut source)
                        _coconut_match_check_7 = True  #640 (line in Coconut source)
            if _coconut_match_check_7:  #640 (line in Coconut source)
                m = _coconut_match_set_name_m  #640 (line in Coconut source)
                func = _coconut_match_set_name_func  #640 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(m, _flat_items(m, func))  #640 (line in Coconut source)

        if not _coconut_match_check_7:  #641 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #641 (line in Coconut source)
            if TYPE_CHECKING:  #641 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #641 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #641 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #641 (line in Coconut source)
                m = _coconut_sentinel  #641 (line in Coconut source)
                func = _coconut_sentinel  #641 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #641 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #641 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #641 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_71  #641 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_72  #641 (line in Coconut source)
                if not _coconut_match_kwargs:  #641 (line in Coconut source)
                    _coconut_match_check_7 = True  #641 (line in Coconut source)
            if _coconut_match_check_7:  #641 (line in Coconut source)
                m = _coconut_match_set_name_m  #641 (line in Coconut source)
                func = _coconut_match_set_name_func  #641 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Monad", m)  #641 (line in Coconut source)



        if _coconut_match_check_7 is False:  #618 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bind[A, B, R, F]:', _coconut_match_args)  #618 (line in Coconut source)




@_coconut_tco  #644 (line in Coconut source)
def bindFrom(func: T.Any, m: T.Any) -> T.Any:  #644 (line in Coconut source)
    """
    bindFrom :: Monad m => (a -> m b) -> m a -> m b
    bindFrom = (=<<)
    """  #648 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, func)  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindFrom)  #644 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #652 (line in Coconut source)

@_coconut_tco  #652 (line in Coconut source)
def seqM(m1: T.Any, m2: _coconut_typevar_M_0) -> _coconut_typevar_M_0:  #652 (line in Coconut source)
    """
    seqM :: Monad m => m a -> m b -> m b
    seqM = (>>)
    """  #656 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda _: m2))  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqM)  #652 (line in Coconut source)


@_coconut_tco  #660 (line in Coconut source)
def join(mm: T.Any) -> T.Any:  #660 (line in Coconut source)
    """
    join :: Monad m => m (m a) -> m a
    -- join is overridden by the __join__ method, if there is one,
    --  and is otherwise bind(mm, id)
    """  #665 (line in Coconut source)
    if (defines)(mm, "__join__") and not (defines)(mm, "__bind__"):  #666 (line in Coconut source)
        return _coconut_tail_call_of(method(mm, "__join__"))()  #666 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mm, ident)  #666 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #660 (line in Coconut source)


def kleisli(f: T.Any, g: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #669 (line in Coconut source)
    """
    kleisli :: Monad m => (a -> m b) -> (b -> m c) -> a -> m c
    kleisli = (>=>)
    """  #673 (line in Coconut source)
    return lambda *args, **kwargs: (bind)(f(*args, **kwargs), g)  #674 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisli)  #669 (line in Coconut source)


@_coconut_tco  #677 (line in Coconut source)
def kleisliFrom(g: T.Any, f: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #677 (line in Coconut source)
    """
    kleisliFrom :: Monad m => (b -> m c) -> (a -> m b) -> a -> m c
    kleisliFrom = (<=<)
    """  #681 (line in Coconut source)
    return _coconut_tail_call_of(kleisli)(f, g)  #682 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisliFrom)  #677 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #685 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #685 (line in Coconut source)

@_coconut_tco  #685 (line in Coconut source)
def liftM(func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_B_5], m: T.Any) -> T.Any:  #685 (line in Coconut source)
    """
    liftM :: Monad m => (a1 -> r) -> m a1 -> m r
    """  #688 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda x: pure(func(x))))  #689 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM)  #685 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #692 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #692 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #692 (line in Coconut source)

@_coconut_tco  #692 (line in Coconut source)
def liftM2(func: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_B_6], _coconut_typevar_C_2], m1: T.Any, m2: T.Any) -> T.Any:  #692 (line in Coconut source)
    """
    liftM2 :: Monad m => (a1 -> a2 -> r) -> m a1 -> m a2 -> m r
    """  #695 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda x: (bind)(m2, (lambda y: pure(func(x, y))))))  #696 (line in Coconut source)


# Semigroup and Monoid:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM2)  #692 (line in Coconut source)


if TYPE_CHECKING:  #702 (line in Coconut source)
    @_coconut_tco  #702 (line in Coconut source)
    def _mappend(x: T.Any, y: T.Any) -> T.Any:  #702 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #702 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #702 (line in Coconut source)
else:  #702 (line in Coconut source)
    @_coconut_tco  #702 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #703 (line in Coconut source)
    def _mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #702 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #702 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #702 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #702 (line in Coconut source)

        if TYPE_CHECKING:  #702 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #702 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #702 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #702 (line in Coconut source)
        if not _coconut_match_check_8:  #705 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #705 (line in Coconut source)
            if TYPE_CHECKING:  #705 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #705 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #705 (line in Coconut source)
                x = _coconut_sentinel  #705 (line in Coconut source)
                y = _coconut_sentinel  #705 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #705 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #705 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #705 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_73  #705 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_74  #705 (line in Coconut source)
                if not _coconut_match_kwargs:  #705 (line in Coconut source)
                    _coconut_match_check_8 = True  #705 (line in Coconut source)
            if _coconut_match_check_8:  #705 (line in Coconut source)
                x = _coconut_match_set_name_x  #705 (line in Coconut source)
                y = _coconut_match_set_name_y  #705 (line in Coconut source)
                if (defines)(x, "__mappend__"):  #705 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__mappend__"))(y)  #705 (line in Coconut source)
                else:  #705 (line in Coconut source)
                    _coconut_match_check_8 = False  #705 (line in Coconut source)

        if not _coconut_match_check_8:  #706 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #706 (line in Coconut source)
            if TYPE_CHECKING:  #706 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #706 (line in Coconut source)
            if _coconut_match_args_len == 2:  #706 (line in Coconut source)
                if _coconut_match_args[0] is None:  #706 (line in Coconut source)
                    if not _coconut_match_kwargs:  #706 (line in Coconut source)
                        _coconut_match_check_8 = True  #706 (line in Coconut source)
            if _coconut_match_check_8:  #706 (line in Coconut source)

                return None  #706 (line in Coconut source)

        if not _coconut_match_check_8:  #707 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #707 (line in Coconut source)
            if TYPE_CHECKING:  #707 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #707 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #707 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #707 (line in Coconut source)
                x = _coconut_sentinel  #707 (line in Coconut source)
                y = _coconut_sentinel  #707 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #707 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #707 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #707 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_75):  #707 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_75  #707 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_76  #707 (line in Coconut source)
                    if not _coconut_match_kwargs:  #707 (line in Coconut source)
                        _coconut_match_check_8 = True  #707 (line in Coconut source)
            if _coconut_match_check_8:  #707 (line in Coconut source)
                x = _coconut_match_set_name_x  #707 (line in Coconut source)
                y = _coconut_match_set_name_y  #707 (line in Coconut source)
                if len(x) == len(y):  #707 (line in Coconut source)

                    return tuple((mappend(a, b) for a, b in zip(x, y)))  #707 (line in Coconut source)
                else:  #707 (line in Coconut source)
                    _coconut_match_check_8 = False  #707 (line in Coconut source)

        if not _coconut_match_check_8:  #708 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #708 (line in Coconut source)
            if TYPE_CHECKING:  #708 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #708 (line in Coconut source)
            if _coconut_match_args_len == 2:  #708 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_args[0]):  #708 (line in Coconut source)
                    if not _coconut_match_kwargs:  #708 (line in Coconut source)
                        _coconut_match_check_8 = True  #708 (line in Coconut source)
            if _coconut_match_check_8:  #708 (line in Coconut source)

                raise TypeError("mappend: tuples must have the same length")  #709 (line in Coconut source)

        if not _coconut_match_check_8:  #710 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #710 (line in Coconut source)
            if TYPE_CHECKING:  #710 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #710 (line in Coconut source)
            if _coconut_match_args_len == 2:  #710 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (bool, int, float, complex)):  #710 (line in Coconut source)
                    if not _coconut_match_kwargs:  #710 (line in Coconut source)
                        _coconut_match_check_8 = True  #710 (line in Coconut source)
            if _coconut_match_check_8:  #710 (line in Coconut source)

                raise TypeError(  #711 (line in Coconut source)
                    "numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #712 (line in Coconut source)

        if not _coconut_match_check_8:  #714 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #714 (line in Coconut source)
            if TYPE_CHECKING:  #714 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #714 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #714 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #714 (line in Coconut source)
                x = _coconut_sentinel  #714 (line in Coconut source)
                y = _coconut_sentinel  #714 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #714 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #714 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #714 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_77, (str, bytes, list)):  #714 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_77  #714 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_78  #714 (line in Coconut source)
                    if not _coconut_match_kwargs:  #714 (line in Coconut source)
                        _coconut_match_check_8 = True  #714 (line in Coconut source)
            if _coconut_match_check_8:  #714 (line in Coconut source)
                x = _coconut_match_set_name_x  #714 (line in Coconut source)
                y = _coconut_match_set_name_y  #714 (line in Coconut source)

                return x + y  #714 (line in Coconut source)

        if not _coconut_match_check_8:  #715 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #715 (line in Coconut source)
            if TYPE_CHECKING:  #715 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #715 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #715 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #715 (line in Coconut source)
                x = _coconut_sentinel  #715 (line in Coconut source)
                y = _coconut_sentinel  #715 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #715 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #715 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #715 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_79, (set, frozenset)):  #715 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_79  #715 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_80  #715 (line in Coconut source)
                    if not _coconut_match_kwargs:  #715 (line in Coconut source)
                        _coconut_match_check_8 = True  #715 (line in Coconut source)
            if _coconut_match_check_8:  #715 (line in Coconut source)
                x = _coconut_match_set_name_x  #715 (line in Coconut source)
                y = _coconut_match_set_name_y  #715 (line in Coconut source)

                return x | y  #715 (line in Coconut source)

        if not _coconut_match_check_8:  #716 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #716 (line in Coconut source)
            if TYPE_CHECKING:  #716 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #716 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #716 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #716 (line in Coconut source)
                x = _coconut_sentinel  #716 (line in Coconut source)
                y = _coconut_sentinel  #716 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #716 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #716 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #716 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_81, _Mapping):  #716 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_81  #716 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_82  #716 (line in Coconut source)
                    if not _coconut_match_kwargs:  #716 (line in Coconut source)
                        _coconut_match_check_8 = True  #716 (line in Coconut source)
            if _coconut_match_check_8:  #716 (line in Coconut source)
                x = _coconut_match_set_name_x  #716 (line in Coconut source)
                y = _coconut_match_set_name_y  #716 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, (flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: y.items(), lambda: x.items()))))  #716 (line in Coconut source)

        if not _coconut_match_check_8:  #717 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #717 (line in Coconut source)
            if TYPE_CHECKING:  #717 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #717 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #717 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #717 (line in Coconut source)
                f = _coconut_sentinel  #717 (line in Coconut source)
                g = _coconut_sentinel  #717 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #717 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #717 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #717 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_83):  #717 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_83  #717 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_84  #717 (line in Coconut source)
                    if not _coconut_match_kwargs:  #717 (line in Coconut source)
                        _coconut_match_check_8 = True  #717 (line in Coconut source)
            if _coconut_match_check_8:  #717 (line in Coconut source)
                f = _coconut_match_set_name_f  #717 (line in Coconut source)
                g = _coconut_match_set_name_g  #717 (line in Coconut source)

                return lambda *args, **kwargs: mappend(f(*args, **kwargs), g(*args, **kwargs))  #717 (line in Coconut source)

        if not _coconut_match_check_8:  #718 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #718 (line in Coconut source)
            if TYPE_CHECKING:  #718 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #718 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #718 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #718 (line in Coconut source)
                x = _coconut_sentinel  #718 (line in Coconut source)
                y = _coconut_sentinel  #718 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #718 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #718 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #718 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_85, _Iterator):  #718 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_85  #718 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_86  #718 (line in Coconut source)
                    if not _coconut_match_kwargs:  #718 (line in Coconut source)
                        _coconut_match_check_8 = True  #718 (line in Coconut source)
            if _coconut_match_check_8:  #718 (line in Coconut source)
                x = _coconut_match_set_name_x  #718 (line in Coconut source)
                y = _coconut_match_set_name_y  #718 (line in Coconut source)
# (only a data type with any number of fields, data Xs(*xs), is a list of them)
                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #718 (line in Coconut source)


        if not _coconut_match_check_8:  #720 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #720 (line in Coconut source)
            if TYPE_CHECKING:  #720 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #720 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #720 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #720 (line in Coconut source)
                x = _coconut_sentinel  #720 (line in Coconut source)
                y = _coconut_sentinel  #720 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #720 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #720 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #720 (line in Coconut source)
                if (_is_data)(_coconut_match_temp_87):  #720 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_87  #720 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_88  #720 (line in Coconut source)
                    if not _coconut_match_kwargs:  #720 (line in Coconut source)
                        _coconut_match_check_8 = True  #720 (line in Coconut source)
            if _coconut_match_check_8:  #720 (line in Coconut source)
                x = _coconut_match_set_name_x  #720 (line in Coconut source)
                y = _coconut_match_set_name_y  #720 (line in Coconut source)

                return _coconut_tail_call_of(safe_call(  #721 (line in Coconut source)
                    _coconut_implicit_lambda(lambda _=None:  #723 (line in Coconut source)
                    rebuild(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))))  #721 (line in Coconut source)
                    .expect_error(TypeError)  #722 (line in Coconut source)
                    .result_or_else)(lambda _: noInstance("Semigroup", x))  #723 (line in Coconut source)

        if not _coconut_match_check_8:  #725 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #725 (line in Coconut source)
            if TYPE_CHECKING:  #725 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #725 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #725 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #725 (line in Coconut source)
                x = _coconut_sentinel  #725 (line in Coconut source)
                y = _coconut_sentinel  #725 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #725 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #725 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #725 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_89, _Iterable):  #725 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_89  #725 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_90  #725 (line in Coconut source)
                    if not _coconut_match_kwargs:  #725 (line in Coconut source)
                        _coconut_match_check_8 = True  #725 (line in Coconut source)
            if _coconut_match_check_8:  #725 (line in Coconut source)
                x = _coconut_match_set_name_x  #725 (line in Coconut source)
                y = _coconut_match_set_name_y  #725 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #725 (line in Coconut source)

        if not _coconut_match_check_8:  #726 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #726 (line in Coconut source)
            if TYPE_CHECKING:  #726 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #726 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #726 (line in Coconut source)
                x = _coconut_sentinel  #726 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #726 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #726 (line in Coconut source)
                if not _coconut_match_kwargs:  #726 (line in Coconut source)
                    _coconut_match_check_8 = True  #726 (line in Coconut source)
            if _coconut_match_check_8:  #726 (line in Coconut source)
                x = _coconut_match_set_name_x  #726 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Semigroup", x)  #726 (line in Coconut source)



        if _coconut_match_check_8 is False:  #702 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mappend:', _coconut_match_args)  #702 (line in Coconut source)




if TYPE_CHECKING:  #729 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #729 (line in Coconut source)
    def mappend(x: _coconut_typevar_A_10, y: _coconut_typevar_A_10) -> _coconut_typevar_A_10:  #729 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #729 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #729 (line in Coconut source)
else:  #729 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #729 (line in Coconut source)
    def mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #729 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #729 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #729 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #729 (line in Coconut source)

        if TYPE_CHECKING:  #729 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #729 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #729 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #729 (line in Coconut source)
        if not _coconut_match_check_9:  #739 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #739 (line in Coconut source)
            if TYPE_CHECKING:  #739 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #739 (line in Coconut source)
                y = _coconut_sentinel  #739 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #739 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0]  #739 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #739 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_91, Mempty):  #739 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_data_fields(_coconut_match_temp_91, Mempty, 'Mempty', 0)  #739 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_92  #739 (line in Coconut source)
                    if _coconut_match_temp_93 is not None:  #739 (line in Coconut source)
                        if not _coconut_match_kwargs:  #739 (line in Coconut source)
                            _coconut_match_check_9 = True  #739 (line in Coconut source)
            if _coconut_match_check_9:  #739 (line in Coconut source)
                y = _coconut_match_set_name_y  #739 (line in Coconut source)

                return y  #739 (line in Coconut source)

        if not _coconut_match_check_9:  #740 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #740 (line in Coconut source)
            if TYPE_CHECKING:  #740 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #740 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #740 (line in Coconut source)
                x = _coconut_sentinel  #740 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #740 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #740 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[1]  #740 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_94, Mempty):  #740 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_data_fields(_coconut_match_temp_94, Mempty, 'Mempty', 0)  #740 (line in Coconut source)
                    if _coconut_match_temp_95 is not None:  #740 (line in Coconut source)
                        if not _coconut_match_kwargs:  #740 (line in Coconut source)
                            _coconut_match_check_9 = True  #740 (line in Coconut source)
            if _coconut_match_check_9:  #740 (line in Coconut source)
                x = _coconut_match_set_name_x  #740 (line in Coconut source)

                return x  #740 (line in Coconut source)

        if not _coconut_match_check_9:  #741 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #741 (line in Coconut source)
            if TYPE_CHECKING:  #741 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #741 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #741 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #741 (line in Coconut source)
                x = _coconut_sentinel  #741 (line in Coconut source)
                y = _coconut_sentinel  #741 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #741 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #741 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #741 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_96  #741 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_97  #741 (line in Coconut source)
                if not _coconut_match_kwargs:  #741 (line in Coconut source)
                    _coconut_match_check_9 = True  #741 (line in Coconut source)
            if _coconut_match_check_9:  #741 (line in Coconut source)
                x = _coconut_match_set_name_x  #741 (line in Coconut source)
                y = _coconut_match_set_name_y  #741 (line in Coconut source)

                return (lambda rx: _mappend(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #741 (line in Coconut source)



        if _coconut_match_check_9 is False:  #729 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mappend[A]:', _coconut_match_args)  #729 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #744 (line in Coconut source)

def mconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #744 (line in Coconut source)
    """
    mconcat :: Monoid a => [a] -> a
    """  #747 (line in Coconut source)
    return (reduce)(lambda acc, x: mappend(x, acc), reversed(tuple(xs)), mempty)  #748 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #744 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #751 (line in Coconut source)

def sconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> _coconut_typevar_A_12:  #751 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #754 (line in Coconut source)
    return reduce(mappend, xs)  #755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #751 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #758 (line in Coconut source)

@_coconut_tco  #758 (line in Coconut source)
def stimes(n: int, x: _coconut_typevar_A_13) -> _coconut_typevar_A_13:  #758 (line in Coconut source)
    """
    stimes :: (Integral b, Semigroup a) => b -> a -> a
    """  #761 (line in Coconut source)
    if n <= 0:  #762 (line in Coconut source)
        raise ValueError("stimes: positive multiplier expected")  #763 (line in Coconut source)
    return _coconut_tail_call_of((sconcat))((x,) * n)  #764 (line in Coconut source)


# Alternative and MonadPlus:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimes)  #758 (line in Coconut source)


if TYPE_CHECKING:  #770 (line in Coconut source)
    @_coconut_tco  #770 (line in Coconut source)
    def _alt(x: T.Any, y: T.Any) -> T.Any:  #770 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #770 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #770 (line in Coconut source)
else:  #770 (line in Coconut source)
    @_coconut_tco  #770 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #771 (line in Coconut source)
    def _alt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #770 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #770 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #770 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #770 (line in Coconut source)

        if TYPE_CHECKING:  #770 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #770 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #770 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #770 (line in Coconut source)
        if not _coconut_match_check_10:  #773 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #773 (line in Coconut source)
            if TYPE_CHECKING:  #773 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #773 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #773 (line in Coconut source)
                x = _coconut_sentinel  #773 (line in Coconut source)
                y = _coconut_sentinel  #773 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #773 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #773 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #773 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_98  #773 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_99  #773 (line in Coconut source)
                if not _coconut_match_kwargs:  #773 (line in Coconut source)
                    _coconut_match_check_10 = True  #773 (line in Coconut source)
            if _coconut_match_check_10:  #773 (line in Coconut source)
                x = _coconut_match_set_name_x  #773 (line in Coconut source)
                y = _coconut_match_set_name_y  #773 (line in Coconut source)
                if (defines)(x, "__alt__"):  #773 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__alt__"))(y)  #773 (line in Coconut source)
                else:  #773 (line in Coconut source)
                    _coconut_match_check_10 = False  #773 (line in Coconut source)

        if not _coconut_match_check_10:  #774 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #774 (line in Coconut source)
            if TYPE_CHECKING:  #774 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #774 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #774 (line in Coconut source)
                y = _coconut_sentinel  #774 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #774 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (Fail, Empty)):  #774 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #774 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_100  #774 (line in Coconut source)
                    if not _coconut_match_kwargs:  #774 (line in Coconut source)
                        _coconut_match_check_10 = True  #774 (line in Coconut source)
            if _coconut_match_check_10:  #774 (line in Coconut source)
                y = _coconut_match_set_name_y  #774 (line in Coconut source)
# a monad transformer that has no instance of its own uses the inner monad's
                return y  #774 (line in Coconut source)


        if not _coconut_match_check_10:  #776 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #776 (line in Coconut source)
            if TYPE_CHECKING:  #776 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #776 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #776 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #776 (line in Coconut source)
                x = _coconut_sentinel  #776 (line in Coconut source)
                y = _coconut_sentinel  #776 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #776 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #776 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #776 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_101  #776 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_102  #776 (line in Coconut source)
                if not _coconut_match_kwargs:  #776 (line in Coconut source)
                    _coconut_match_check_10 = True  #776 (line in Coconut source)
            if _coconut_match_check_10:  #776 (line in Coconut source)
                x = _coconut_match_set_name_x  #776 (line in Coconut source)
                y = _coconut_match_set_name_y  #776 (line in Coconut source)
                if (defines)(x, "__controlT__"):  #776 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__controlT__"))(lambda run: (alt)(run(x), run(y)))  #776 (line in Coconut source)
                else:  #776 (line in Coconut source)
                    _coconut_match_check_10 = False  #776 (line in Coconut source)

        if not _coconut_match_check_10:  #777 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #777 (line in Coconut source)
            if TYPE_CHECKING:  #777 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #777 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #777 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #777 (line in Coconut source)
                x = _coconut_sentinel  #777 (line in Coconut source)
                y = _coconut_sentinel  #777 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #777 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #777 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #777 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_103, Polymorphic):  #777 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_103  #777 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_104  #777 (line in Coconut source)
                    if not _coconut_match_kwargs:  #777 (line in Coconut source)
                        _coconut_match_check_10 = True  #777 (line in Coconut source)
            if _coconut_match_check_10:  #777 (line in Coconut source)
                x = _coconut_match_set_name_x  #777 (line in Coconut source)
                y = _coconut_match_set_name_y  #777 (line in Coconut source)

                return ByType("<|>", lambda example: alt((asTypeOf)(x, example), (asTypeOf)(y, example)))  #777 (line in Coconut source)

        if not _coconut_match_check_10:  #778 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #778 (line in Coconut source)
            if TYPE_CHECKING:  #778 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #778 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #778 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #778 (line in Coconut source)
                x = _coconut_sentinel  #778 (line in Coconut source)
                y = _coconut_sentinel  #778 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #778 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #778 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #778 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_105, (str, bytes, list, tuple)):  #778 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_105  #778 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_106  #778 (line in Coconut source)
                    if not _coconut_match_kwargs:  #778 (line in Coconut source)
                        _coconut_match_check_10 = True  #778 (line in Coconut source)
            if _coconut_match_check_10:  #778 (line in Coconut source)
                x = _coconut_match_set_name_x  #778 (line in Coconut source)
                y = _coconut_match_set_name_y  #778 (line in Coconut source)

                return x + y  #778 (line in Coconut source)

        if not _coconut_match_check_10:  #779 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #779 (line in Coconut source)
            if TYPE_CHECKING:  #779 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #779 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #779 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #779 (line in Coconut source)
                x = _coconut_sentinel  #779 (line in Coconut source)
                y = _coconut_sentinel  #779 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #779 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #779 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #779 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_107, _Iterator):  #779 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_107  #779 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_108  #779 (line in Coconut source)
                    if not _coconut_match_kwargs:  #779 (line in Coconut source)
                        _coconut_match_check_10 = True  #779 (line in Coconut source)
            if _coconut_match_check_10:  #779 (line in Coconut source)
                x = _coconut_match_set_name_x  #779 (line in Coconut source)
                y = _coconut_match_set_name_y  #779 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #779 (line in Coconut source)

        if not _coconut_match_check_10:  #780 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #780 (line in Coconut source)
            if TYPE_CHECKING:  #780 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #780 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #780 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #780 (line in Coconut source)
                x = _coconut_sentinel  #780 (line in Coconut source)
                y = _coconut_sentinel  #780 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #780 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #780 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #780 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_109, _Iterable):  #780 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_109  #780 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_110  #780 (line in Coconut source)
                    if not _coconut_match_kwargs:  #780 (line in Coconut source)
                        _coconut_match_check_10 = True  #780 (line in Coconut source)
            if _coconut_match_check_10:  #780 (line in Coconut source)
                x = _coconut_match_set_name_x  #780 (line in Coconut source)
                y = _coconut_match_set_name_y  #780 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #780 (line in Coconut source)

        if not _coconut_match_check_10:  #781 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #781 (line in Coconut source)
            if TYPE_CHECKING:  #781 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #781 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #781 (line in Coconut source)
                x = _coconut_sentinel  #781 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #781 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #781 (line in Coconut source)
                if not _coconut_match_kwargs:  #781 (line in Coconut source)
                    _coconut_match_check_10 = True  #781 (line in Coconut source)
            if _coconut_match_check_10:  #781 (line in Coconut source)
                x = _coconut_match_set_name_x  #781 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Alternative", x)  #781 (line in Coconut source)



        if _coconut_match_check_10 is False:  #770 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alt:', _coconut_match_args)  #770 (line in Coconut source)




if TYPE_CHECKING:  #784 (line in Coconut source)
    @_coconut_tco  #784 (line in Coconut source)
    def alt(x: T.Any, y: T.Any) -> T.Any:  #784 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #784 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #784 (line in Coconut source)
else:  #784 (line in Coconut source)
    @_coconut_tco  #784 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #790 (line in Coconut source)
    def alt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #784 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #784 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #784 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #784 (line in Coconut source)
        while True:  #784 (line in Coconut source)

            _coconut_match_check_11 = False  # type: _coconut.bool  #784 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #784 (line in Coconut source)

            if TYPE_CHECKING:  #784 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #784 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #784 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #784 (line in Coconut source)
            if not _coconut_match_check_11:  #792 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #792 (line in Coconut source)
                if TYPE_CHECKING:  #792 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #792 (line in Coconut source)
                    y = _coconut_sentinel  #792 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #792 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_args[0]  #792 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #792 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_111, Empty):  #792 (line in Coconut source)
                        _coconut_match_temp_113 = _coconut_match_data_fields(_coconut_match_temp_111, Empty, 'Empty', 0)  #792 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_112  #792 (line in Coconut source)
                        if _coconut_match_temp_113 is not None:  #792 (line in Coconut source)
                            if not _coconut_match_kwargs:  #792 (line in Coconut source)
                                _coconut_match_check_11 = True  #792 (line in Coconut source)
                if _coconut_match_check_11:  #792 (line in Coconut source)
                    y = _coconut_match_set_name_y  #792 (line in Coconut source)

                    return y  #792 (line in Coconut source)

            if not _coconut_match_check_11:  #793 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #793 (line in Coconut source)
                if TYPE_CHECKING:  #793 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #793 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #793 (line in Coconut source)
                    x = _coconut_sentinel  #793 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #793 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #793 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[1]  #793 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_114, Empty):  #793 (line in Coconut source)
                        _coconut_match_temp_115 = _coconut_match_data_fields(_coconut_match_temp_114, Empty, 'Empty', 0)  #793 (line in Coconut source)
                        if _coconut_match_temp_115 is not None:  #793 (line in Coconut source)
                            if not _coconut_match_kwargs:  #793 (line in Coconut source)
                                _coconut_match_check_11 = True  #793 (line in Coconut source)
                if _coconut_match_check_11:  #793 (line in Coconut source)
                    x = _coconut_match_set_name_x  #793 (line in Coconut source)

                    return x  #793 (line in Coconut source)

            if not _coconut_match_check_11:  #794 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #794 (line in Coconut source)
                if TYPE_CHECKING:  #794 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #794 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #794 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #794 (line in Coconut source)
                    x = _coconut_sentinel  #794 (line in Coconut source)
                    y = _coconut_sentinel  #794 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #794 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #794 (line in Coconut source)
                    _coconut_match_temp_117 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #794 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_116, Generalizable):  #794 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_116  #794 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_117  #794 (line in Coconut source)
                        if not _coconut_match_kwargs:  #794 (line in Coconut source)
                            _coconut_match_check_11 = True  #794 (line in Coconut source)
                if _coconut_match_check_11:  #794 (line in Coconut source)
                    x = _coconut_match_set_name_x  #794 (line in Coconut source)
                    y = _coconut_match_set_name_y  #794 (line in Coconut source)
                    if (defines)(x, "__alt__"):  #794 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__alt__"))(y)  #794 (line in Coconut source)
                    else:  #794 (line in Coconut source)
                        _coconut_match_check_11 = False  #794 (line in Coconut source)

            if not _coconut_match_check_11:  #795 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #795 (line in Coconut source)
                if TYPE_CHECKING:  #795 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #795 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #795 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #795 (line in Coconut source)
                    x = _coconut_sentinel  #795 (line in Coconut source)
                    y = _coconut_sentinel  #795 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #795 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #795 (line in Coconut source)
                    _coconut_match_temp_119 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #795 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_118, Generalizable):  #795 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_118  #795 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_119  #795 (line in Coconut source)
                        if not _coconut_match_kwargs:  #795 (line in Coconut source)
                            _coconut_match_check_11 = True  #795 (line in Coconut source)
                if _coconut_match_check_11:  #795 (line in Coconut source)
                    x = _coconut_match_set_name_x  #795 (line in Coconut source)
                    y = _coconut_match_set_name_y  #795 (line in Coconut source)

                    try:  #795 (line in Coconut source)
                        _coconut_tre_check_0 = alt is _coconut_recursive_func_1  #795 (line in Coconut source)
                    except _coconut.NameError:  #795 (line in Coconut source)
                        _coconut_tre_check_0 = False  #795 (line in Coconut source)
                    if _coconut_tre_check_0:  #795 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.generalize(), y)  #795 (line in Coconut source)
                        continue  #795 (line in Coconut source)
                    else:  #795 (line in Coconut source)
                        return _coconut_tail_call_of(alt)(x.generalize(), y)  #795 (line in Coconut source)


            if not _coconut_match_check_11:  #796 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #796 (line in Coconut source)
                if TYPE_CHECKING:  #796 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #796 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #796 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #796 (line in Coconut source)
                    x = _coconut_sentinel  #796 (line in Coconut source)
                    y = _coconut_sentinel  #796 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #796 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #796 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #796 (line in Coconut source)
                    if ((isinstance)(  #796 (line in Coconut source)
                        _coconut_match_temp_120, Polymorphic)) and ((isinstance)(_coconut_match_temp_121, Generalizable)):  #797 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_120  #796 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_121  #796 (line in Coconut source)
                        if not _coconut_match_kwargs:  #796 (line in Coconut source)
                            _coconut_match_check_11 = True  #796 (line in Coconut source)
                if _coconut_match_check_11:  #796 (line in Coconut source)
                    x = _coconut_match_set_name_x  #796 (line in Coconut source)
                    y = _coconut_match_set_name_y  #796 (line in Coconut source)
                    if not ((defines)(y, "__alt__") and (isinstance)(x, (Pure, Fail))):  #798 (line in Coconut source)

                        try:  #799 (line in Coconut source)
                            _coconut_tre_check_0 = alt is _coconut_recursive_func_1  #799 (line in Coconut source)
                        except _coconut.NameError:  #799 (line in Coconut source)
                            _coconut_tre_check_0 = False  #799 (line in Coconut source)
                        if _coconut_tre_check_0:  #799 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x,  #796 (line in Coconut source)
                                y.generalize())  #799 (line in Coconut source)
                            continue  #796 (line in Coconut source)
                        else:  #799 (line in Coconut source)
                            return _coconut_tail_call_of(alt)(x, y.generalize())  #799 (line in Coconut source)

                    else:  #798 (line in Coconut source)
                        _coconut_match_check_11 = False  #796 (line in Coconut source)

            if not _coconut_match_check_11:  #800 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #800 (line in Coconut source)
                if TYPE_CHECKING:  #800 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #800 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #800 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #800 (line in Coconut source)
                    x = _coconut_sentinel  #800 (line in Coconut source)
                    y = _coconut_sentinel  #800 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #800 (line in Coconut source)
                    _coconut_match_temp_122 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #800 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #800 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_122  #800 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_123  #800 (line in Coconut source)
                    if not _coconut_match_kwargs:  #800 (line in Coconut source)
                        _coconut_match_check_11 = True  #800 (line in Coconut source)
                if _coconut_match_check_11:  #800 (line in Coconut source)
                    x = _coconut_match_set_name_x  #800 (line in Coconut source)
                    y = _coconut_match_set_name_y  #800 (line in Coconut source)

                    return (lambda rx: _alt(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #800 (line in Coconut source)



            if _coconut_match_check_11 is False:  #784 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def alt:', _coconut_match_args)  #784 (line in Coconut source)
            return None  #784 (line in Coconut source)

    _coconut_recursive_func_1 = alt  #784 (line in Coconut source)



mplus = alt  #803 (line in Coconut source)

#: mzero :: MonadPlus m => m a
mzero: T.Any = empty  #806 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #806 (line in Coconut source)


@_coconut_tco  #809 (line in Coconut source)
def guard(cond: bool) -> T.Any:  #809 (line in Coconut source)
    """
    guard :: Alternative f => Bool -> f ()
    """  #812 (line in Coconut source)
    if cond:  #813 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #813 (line in Coconut source)
    return empty  #813 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guard)  #809 (line in Coconut source)


@_coconut_tco  #816 (line in Coconut source)
def optional(xs: T.Any) -> T.Any:  #816 (line in Coconut source)
    """
    import Control.Applicative
    optional :: Alternative f => f a -> f (Maybe a)
    """  #820 (line in Coconut source)
    from prelude.base.types import Just  #821 (line in Coconut source)
    from prelude.base.types import nothing  #821 (line in Coconut source)
    return _coconut_tail_call_of((alt))(fmap(Just, xs), pure(nothing))  #822 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #816 (line in Coconut source)


if TYPE_CHECKING:  #825 (line in Coconut source)
    @_coconut_tco  #825 (line in Coconut source)
    def onwards(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #825 (line in Coconut source)
        """bind, without going a level deeper if there's no action to run."""  #825 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #825 (line in Coconut source)
else:  #825 (line in Coconut source)
    @_coconut_tco  #825 (line in Coconut source)
    @_coconut_match_params('0 m, func', {"m": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #826 (line in Coconut source)
    def onwards(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #825 (line in Coconut source)
        """bind, without going a level deeper if there's no action to run."""  #825 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #825 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #825 (line in Coconut source)

        if TYPE_CHECKING:  #825 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #825 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #825 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #825 (line in Coconut source)
        if not _coconut_match_check_12:  #828 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #828 (line in Coconut source)
            if TYPE_CHECKING:  #828 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #828 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #828 (line in Coconut source)
                x = _coconut_sentinel  #828 (line in Coconut source)
                func = _coconut_sentinel  #828 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #828 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[0]  #828 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #828 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_124, Pure):  #828 (line in Coconut source)
                    _coconut_match_temp_126 = _coconut_match_data_fields(_coconut_match_temp_124, Pure, 'Pure', 1)  #828 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_125  #828 (line in Coconut source)
                    if _coconut_match_temp_126 is not None:  #828 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_126[0]  #828 (line in Coconut source)
                        if not _coconut_match_kwargs:  #828 (line in Coconut source)
                            _coconut_match_check_12 = True  #828 (line in Coconut source)
            if _coconut_match_check_12:  #828 (line in Coconut source)
                x = _coconut_match_set_name_x  #828 (line in Coconut source)
                func = _coconut_match_set_name_func  #828 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #828 (line in Coconut source)

        if not _coconut_match_check_12:  #829 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #829 (line in Coconut source)
            if TYPE_CHECKING:  #829 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #829 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #829 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #829 (line in Coconut source)
                m = _coconut_sentinel  #829 (line in Coconut source)
                func = _coconut_sentinel  #829 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #829 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #829 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #829 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_127  #829 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_128  #829 (line in Coconut source)
                if not _coconut_match_kwargs:  #829 (line in Coconut source)
                    _coconut_match_check_12 = True  #829 (line in Coconut source)
            if _coconut_match_check_12:  #829 (line in Coconut source)
                m = _coconut_match_set_name_m  #829 (line in Coconut source)
                func = _coconut_match_set_name_func  #829 (line in Coconut source)

                return _coconut_tail_call_of((bind))(m, func)  #829 (line in Coconut source)



        if _coconut_match_check_12 is False:  #825 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def onwards:', _coconut_match_args)  #825 (line in Coconut source)




__all__ = [  #832 (line in Coconut source)
    "onwards",  #833 (line in Coconut source)
    "bot",  #834 (line in Coconut source)
    "Monadic",  #835 (line in Coconut source)
    "Polymorphic",  #836 (line in Coconut source)
    "Pure",  #837 (line in Coconut source)
    "Fail",  #838 (line in Coconut source)
    "Mempty",  #839 (line in Coconut source)
    "Empty",  #840 (line in Coconut source)
    "Deferred",  #841 (line in Coconut source)
    "DeferredBind",  #842 (line in Coconut source)
    "Lift",  #843 (line in Coconut source)
    "LiftIO",  #844 (line in Coconut source)
    "lift",  #845 (line in Coconut source)
    "liftIO",  #846 (line in Coconut source)
    "rebuild",  #847 (line in Coconut source)
    "pure_as",  #848 (line in Coconut source)
    "fail_as",  #849 (line in Coconut source)
    "mempty_as",  #850 (line in Coconut source)
    "empty_as",  #851 (line in Coconut source)
    "mempty",  #852 (line in Coconut source)
    "empty",  #853 (line in Coconut source)
    "pure",  #854 (line in Coconut source)
    "return_",  #855 (line in Coconut source)
    "fail",  #856 (line in Coconut source)
    "asTypeOf",  #857 (line in Coconut source)
    "asActionOf",  #858 (line in Coconut source)
    "SupportsFmap",  #859 (line in Coconut source)
    "fmap",  #860 (line in Coconut source)
    "fmapConst",  #861 (line in Coconut source)
    "fmapFlipped",  #862 (line in Coconut source)
    "fmapConstFlipped",  #863 (line in Coconut source)
    "void",  #864 (line in Coconut source)
    "ap",  #865 (line in Coconut source)
    "liftA",  #866 (line in Coconut source)
    "liftA2",  #867 (line in Coconut source)
    "liftA3",  #868 (line in Coconut source)
    "seqAr",  #869 (line in Coconut source)
    "seqAl",  #870 (line in Coconut source)
    "apFlipped",  #871 (line in Coconut source)
    "SupportsBind",  #872 (line in Coconut source)
    "bind",  #873 (line in Coconut source)
    "bindFrom",  #874 (line in Coconut source)
    "seqM",  #875 (line in Coconut source)
    "join",  #876 (line in Coconut source)
    "kleisli",  #877 (line in Coconut source)
    "kleisliFrom",  #878 (line in Coconut source)
    "liftM",  #879 (line in Coconut source)
    "liftM2",  #880 (line in Coconut source)
    "mappend",  #881 (line in Coconut source)
    "mconcat",  #882 (line in Coconut source)
    "sconcat",  #883 (line in Coconut source)
    "stimes",  #884 (line in Coconut source)
    "alt",  #885 (line in Coconut source)
    "mplus",  #886 (line in Coconut source)
    "mzero",  #887 (line in Coconut source)
    "guard",  #888 (line in Coconut source)
    "optional"]  #889 (line in Coconut source)
