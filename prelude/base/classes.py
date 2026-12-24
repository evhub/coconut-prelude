#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x880e63f8

# Compiled with Coconut version 3.4.0-post_dev37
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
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



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #80 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #80 (line in Coconut source)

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

        _coconut_case_example_0 = example  #125 (line in Coconut source)
        if _is_subtype(_coconut_case_example_0, str):  #125 (line in Coconut source)
            chars = tuple(items)  #126 (line in Coconut source)
            return "".join(chars) if all(((isinstance)(c, str) and len(c) == 1 for c in chars)) else list(chars)  #127 (line in Coconut source)
        _coconut_case_example_1 = _coconut_sentinel  #128 (line in Coconut source)
        if _is_subtype(_coconut_case_example_1, (bytes, bytearray)):  #128 (line in Coconut source)
            byte_values = tuple(items)  #129 (line in Coconut source)
            return (  #130 (line in Coconut source)
                list(byte_values) if not all(((isinstance)(b, int) and 0 <= b < 256 for b in byte_values))  #131 (line in Coconut source)
                else bytearray(byte_values) if _is_subtype(_coconut_case_example_1, bytearray)  #132 (line in Coconut source)
                else bytes(byte_values))  #133 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #135 (line in Coconut source)
        if _is_subtype(_coconut_case_example_2, (range, _MappingView)):  #135 (line in Coconut source)
            return list(items)  #135 (line in Coconut source)
        _coconut_case_example_3 = _coconut_sentinel  # type: ignore  #136 (line in Coconut source)
        if _is_subtype(_coconut_case_example_3, _Mapping):  # type: ignore  #136 (line in Coconut source)
            return _type_of(_coconut_case_example_3)(items)  # type: ignore  #136 (line in Coconut source)
        _coconut_case_example_4 = _coconut_sentinel  #137 (line in Coconut source)
        if _is_subtype(_coconut_case_example_4, _Iterator) or not _is_subtype(_coconut_case_example_4, _Iterable):  #137 (line in Coconut source)
            return iter(tuple(items))  #137 (line in Coconut source)
        _coconut_case_example_5 = _coconut_sentinel  #138 (line in Coconut source)
        return makedata(_type_of(_coconut_case_example_5), *items, fallback_to_init=True)  #138 (line in Coconut source)


else:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    @_coconut_match_params('0 example, items', {"example": 'T.Any', "items": '_coconut.typing.Iterable[T.Any]', "return": 'T.Any'})  #122 (line in Coconut source)
    def rebuild(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
        """Build a container like example (an instance or a type) holding items."""  #121 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #121 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #121 (line in Coconut source)
        if not _coconut_match_check_0:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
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
            raise _coconut_FunctionMatchError('case def rebuild:', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)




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

        _coconut_case_x_0 = x  #166 (line in Coconut source)
        _coconut_case_example_6 = example  #166 (line in Coconut source)
        if (defines)(_coconut_case_example_6, "__pure__"):  #166 (line in Coconut source)
            return method(_coconut_case_example_6, "__pure__")(_coconut_case_x_0)  #166 (line in Coconut source)
        _coconut_case_item_0 = example  #167 (line in Coconut source)
        if _coconut.bool():  #167 (line in Coconut source)
            _coconut_case_example_7 = _coconut_sentinel  #167 (line in Coconut source)
            return type(_coconut_case_example_7)(x)  #167 (line in Coconut source)
        _coconut_case_example_8 = _coconut_sentinel  #168 (line in Coconut source)
        _coconut_case_x_1 = x  #168 (line in Coconut source)
        if _coconut_case_example_8 is Expected:  #168 (line in Coconut source)
            return Expected(_coconut_case_x_1)  #168 (line in Coconut source)
        _coconut_case_item_1 = example  #169 (line in Coconut source)
        if _coconut.bool():  #169 (line in Coconut source)
            _coconut_case_example_9 = _coconut_sentinel  #169 (line in Coconut source)
            return const(x)  #169 (line in Coconut source)
        _coconut_case_item_2 = example  #170 (line in Coconut source)
        if _coconut.bool():  #170 (line in Coconut source)
            _coconut_case_example_10 = _coconut_sentinel  #170 (line in Coconut source)
            return rebuild(_coconut_case_example_10, (x,))  #170 (line in Coconut source)
        _coconut_case_example_11 = _coconut_sentinel  #171 (line in Coconut source)
        return noInstance("Applicative", _coconut_case_example_11)  #171 (line in Coconut source)


else:  #163 (line in Coconut source)
    @_coconut_tco  #163 (line in Coconut source)
    @_coconut_match_params('0 x, example', {"x": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #164 (line in Coconut source)
    def pure_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #163 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #163 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #163 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #163 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #163 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #163 (line in Coconut source)
        if not _coconut_match_check_1:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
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
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #167 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #167 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #167 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_15):  #167 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_15  #167 (line in Coconut source)
                    if not _coconut_match_kwargs:  #167 (line in Coconut source)
                        _coconut_match_check_1 = True  #167 (line in Coconut source)
            if _coconut_match_check_1:  #167 (line in Coconut source)
                x = _coconut_match_set_name_x  #167 (line in Coconut source)
                example = _coconut_match_set_name_example  #167 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(x)  #167 (line in Coconut source)

        if not _coconut_match_check_1:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #168 (line in Coconut source)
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
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #169 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #169 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_18  #169 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_19):  #169 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_19  #169 (line in Coconut source)
                    if not _coconut_match_kwargs:  #169 (line in Coconut source)
                        _coconut_match_check_1 = True  #169 (line in Coconut source)
            if _coconut_match_check_1:  #169 (line in Coconut source)
                x = _coconut_match_set_name_x  #169 (line in Coconut source)
                example = _coconut_match_set_name_example  #169 (line in Coconut source)

                return const(x)  #169 (line in Coconut source)

        if not _coconut_match_check_1:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #170 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #170 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_20  #170 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_21):  #170 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_21  #170 (line in Coconut source)
                    if not _coconut_match_kwargs:  #170 (line in Coconut source)
                        _coconut_match_check_1 = True  #170 (line in Coconut source)
            if _coconut_match_check_1:  #170 (line in Coconut source)
                x = _coconut_match_set_name_x  #170 (line in Coconut source)
                example = _coconut_match_set_name_example  #170 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, (x,))  #170 (line in Coconut source)

        if not _coconut_match_check_1:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #171 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #171 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_22  #171 (line in Coconut source)
                if not _coconut_match_kwargs:  #171 (line in Coconut source)
                    _coconut_match_check_1 = True  #171 (line in Coconut source)
            if _coconut_match_check_1:  #171 (line in Coconut source)
                example = _coconut_match_set_name_example  #171 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Applicative", example)  #171 (line in Coconut source)



        if _coconut_match_check_1 is False:  #163 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pure_as:', _coconut_match_args, _coconut_match_kwargs)  #163 (line in Coconut source)




if TYPE_CHECKING:  #174 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    def fail_as(msg: str, example: T.Any) -> T.Any:  #174 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #174 (line in Coconut source)

        _coconut_case_example_12 = example  #177 (line in Coconut source)
        if (defines)(_coconut_case_example_12, "__fail__"):  #177 (line in Coconut source)
            return method(_coconut_case_example_12, "__fail__")(msg)  #177 (line in Coconut source)
        _coconut_case_item_3 = example  #178 (line in Coconut source)
        if _coconut.bool():  #178 (line in Coconut source)
            _coconut_case_example_13 = _coconut_sentinel  #178 (line in Coconut source)
            return type(_coconut_case_example_13)(error=ValueError(msg))  #178 (line in Coconut source)
        _coconut_case_example_14 = _coconut_sentinel  #179 (line in Coconut source)
        if _coconut_case_example_14 is Expected:  #179 (line in Coconut source)
            return Expected(error=ValueError(msg))  #179 (line in Coconut source)
        _coconut_case_item_4 = example  #180 (line in Coconut source)
        if _coconut.bool():  #180 (line in Coconut source)
            _coconut_case_example_15 = _coconut_sentinel  #180 (line in Coconut source)
            return rebuild(_coconut_case_example_15, ())  #180 (line in Coconut source)
        raise ValueError(msg)  #182 (line in Coconut source)


else:  #174 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    @_coconut_match_params('0 msg, example', {"msg": 'str', "example": 'T.Any', "return": 'T.Any'})  #175 (line in Coconut source)
    def fail_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #174 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #174 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #174 (line in Coconut source)
        if not _coconut_match_check_2:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #177 (line in Coconut source)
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
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #178 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #178 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_25  #178 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_26):  #178 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_26  #178 (line in Coconut source)
                    if not _coconut_match_kwargs:  #178 (line in Coconut source)
                        _coconut_match_check_2 = True  #178 (line in Coconut source)
            if _coconut_match_check_2:  #178 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #178 (line in Coconut source)
                example = _coconut_match_set_name_example  #178 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(error=ValueError(msg))  #178 (line in Coconut source)

        if not _coconut_match_check_2:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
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
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("msg" not in _coconut_match_kwargs):  #181 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[0]  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_2 = True  #181 (line in Coconut source)
            if _coconut_match_check_2:  #181 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #181 (line in Coconut source)

                raise ValueError(msg)  #182 (line in Coconut source)



        if _coconut_match_check_2 is False:  #174 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fail_as:', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)




if TYPE_CHECKING:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def mempty_as(example: T.Any) -> T.Any:  #185 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #185 (line in Coconut source)

        _coconut_case_example_16 = example  #188 (line in Coconut source)
        if (defines)(_coconut_case_example_16, "__mempty__"):  #188 (line in Coconut source)
            return method(_coconut_case_example_16, "__mempty__")()  #188 (line in Coconut source)
        _coconut_case_example_17 = _coconut_sentinel  #189 (line in Coconut source)
        if _coconut_case_example_17 is None or _coconut_case_example_17 is type(None):  #189 (line in Coconut source)
            return None  #189 (line in Coconut source)
        _coconut_case_example_18 = _coconut_sentinel  #190 (line in Coconut source)
        if _is_plain_tuple(_coconut_case_example_18) and not (isinstance)(_coconut_case_example_18, type):  #190 (line in Coconut source)
            return tuple((mempty_as(x) for x in _coconut_case_example_18))  #190 (line in Coconut source)
        _coconut_case_item_5 = example  #191 (line in Coconut source)
        if _coconut.bool():  #191 (line in Coconut source)
            _coconut_case_example_19 = _coconut_sentinel  #191 (line in Coconut source)
            return const(mempty)  #191 (line in Coconut source)
        _coconut_case_example_20 = _coconut_sentinel  #192 (line in Coconut source)
        if _is_subtype(_coconut_case_example_20, (bool, int, float, complex)):  #192 (line in Coconut source)
            raise TypeError(  #193 (line in Coconut source)
                "numbers have multiple Monoid instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #194 (line in Coconut source)
        _coconut_case_item_6 = example  #196 (line in Coconut source)
        if _coconut.bool():  #196 (line in Coconut source)
            _coconut_case_example_21 = _coconut_sentinel  #196 (line in Coconut source)
            return rebuild(_coconut_case_example_21, ())  #196 (line in Coconut source)
        _coconut_case_example_22 = _coconut_sentinel  #197 (line in Coconut source)
        return noInstance("Monoid", _coconut_case_example_22)  #197 (line in Coconut source)


else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #186 (line in Coconut source)
    def mempty_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #185 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #185 (line in Coconut source)
        if not _coconut_match_check_3:  #188 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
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
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #197 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_36  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  #197 (line in Coconut source)
                    _coconut_match_check_3 = True  #197 (line in Coconut source)
            if _coconut_match_check_3:  #197 (line in Coconut source)
                example = _coconut_match_set_name_example  #197 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Monoid", example)  #197 (line in Coconut source)



        if _coconut_match_check_3 is False:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mempty_as:', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)




if TYPE_CHECKING:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def empty_as(example: T.Any) -> T.Any:  #200 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #200 (line in Coconut source)

        _coconut_case_example_23 = example  #203 (line in Coconut source)
        if (defines)(_coconut_case_example_23, "__empty__"):  #203 (line in Coconut source)
            return method(_coconut_case_example_23, "__empty__")()  #203 (line in Coconut source)
# (a monad transformer's: the inner monad's)
        _coconut_case_example_24 = _coconut_sentinel  #205 (line in Coconut source)
        if (defines)(_coconut_case_example_24, "__controlT__"):  #205 (line in Coconut source)
            return method(_coconut_case_example_24, "__controlT__")(lambda _: empty)  #205 (line in Coconut source)
        _coconut_case_item_7 = example  #206 (line in Coconut source)
        if _coconut.bool():  #206 (line in Coconut source)
            _coconut_case_example_25 = _coconut_sentinel  #206 (line in Coconut source)
            return rebuild(_coconut_case_example_25, ())  #206 (line in Coconut source)
        _coconut_case_example_26 = _coconut_sentinel  #207 (line in Coconut source)
        return noInstance("Alternative", _coconut_case_example_26)  #207 (line in Coconut source)


else:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #201 (line in Coconut source)
    def empty_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #200 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #200 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #200 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #200 (line in Coconut source)
        if not _coconut_match_check_4:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #203 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_37  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_4 = True  #203 (line in Coconut source)
            if _coconut_match_check_4:  #203 (line in Coconut source)
                example = _coconut_match_set_name_example  #203 (line in Coconut source)
                if (defines)(example, "__empty__"):  #203 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__empty__"))()  #203 (line in Coconut source)

                else:  #203 (line in Coconut source)
                    _coconut_match_check_4 = False  #203 (line in Coconut source)

        if not _coconut_match_check_4:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #205 (line in Coconut source)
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
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #207 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_40  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_4 = True  #207 (line in Coconut source)
            if _coconut_match_check_4:  #207 (line in Coconut source)
                example = _coconut_match_set_name_example  #207 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Alternative", example)  #207 (line in Coconut source)



        if _coconut_match_check_4 is False:  #200 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def empty_as:', _coconut_match_args, _coconut_match_kwargs)  #200 (line in Coconut source)




class Pure(_coconut.collections.namedtuple("Pure", ('val',)), Polymorphic):  #210 (line in Coconut source)
    """
    pure(x) before it knows what Applicative it's in;
    resolved using the __pure__ method (see asTypeOf)
    """  #214 (line in Coconut source)

    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('val',)  #210 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #210 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #210 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #210 (line in Coconut source)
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



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('val',))  #230 (line in Coconut source)

class Fail(_coconut.collections.namedtuple("Fail", ('msg',)), Polymorphic):  #233 (line in Coconut source)
    """
    fail(msg) before it knows what MonadFail it's in;
    resolved using the __fail__ method (see asTypeOf)
    """  #237 (line in Coconut source)

    __slots__ = ()  #233 (line in Coconut source)
    _coconut_is_data = True  #233 (line in Coconut source)
    __match_args__ = ('msg',)  #233 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #233 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #233 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #233 (line in Coconut source)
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



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #251 (line in Coconut source)

class Deferred(_coconut.collections.namedtuple("Deferred", ('inner', 'op')), Polymorphic):  #254 (line in Coconut source)
    """
    The result of fmap, etc., on a placeholder that can't be applied until
    the placeholder's type is known (like lift(m) or liftIO(io)); resolving
    it resolves inner and then applies op.
    """  #259 (line in Coconut source)

    __slots__ = ()  #254 (line in Coconut source)
    _coconut_is_data = True  #254 (line in Coconut source)
    __match_args__ = ('inner', 'op')  #254 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #254 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #254 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #254 (line in Coconut source)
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



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner', 'op'))  #270 (line in Coconut source)

class DeferredBind(_coconut.collections.namedtuple("DeferredBind", ('inner', 'func')), Polymorphic):  #273 (line in Coconut source)
    """
    Like Deferred, for bind: what func returns is resolved at the same type
    as inner, so it's clear by then that it's in that monad.
    """  #277 (line in Coconut source)

    __slots__ = ()  #273 (line in Coconut source)
    _coconut_is_data = True  #273 (line in Coconut source)
    __match_args__ = ('inner', 'func')  #273 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #273 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #273 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #273 (line in Coconut source)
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



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner', 'func'))  #288 (line in Coconut source)

class ByType(_coconut.collections.namedtuple("ByType", ('name', 'at')), Polymorphic):  #291 (line in Coconut source)
    """
    A class method's result before its type is known, for methods that the
    prelude looks up with a function: at(example) gives it at a type.
    """  #295 (line in Coconut source)

    __slots__ = ()  #291 (line in Coconut source)
    _coconut_is_data = True  #291 (line in Coconut source)
    __match_args__ = ('name', 'at')  #291 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #291 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #291 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #291 (line in Coconut source)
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
        return f"<{self.name}>"  #306 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'at'))  #306 (line in Coconut source)

class Lift(_coconut.collections.namedtuple("Lift", ('m',)), Polymorphic):  #309 (line in Coconut source)
    """
    lift(m) before it knows what monad transformer it's lifting into;
    resolved using the __lift__ method (see asTypeOf)
    """  #313 (line in Coconut source)

    __slots__ = ()  #309 (line in Coconut source)
    _coconut_is_data = True  #309 (line in Coconut source)
    __match_args__ = ('m',)  #309 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #309 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #309 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #309 (line in Coconut source)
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



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m',))  #324 (line in Coconut source)

class LiftIO(_coconut.collections.namedtuple("LiftIO", ('io',)), Polymorphic):  #327 (line in Coconut source)
    """
    liftIO(io) before it knows what monad it's lifting into;
    resolved using the __liftIO__ method (see asTypeOf)
    """  #331 (line in Coconut source)

    __slots__ = ()  #327 (line in Coconut source)
    _coconut_is_data = True  #327 (line in Coconut source)
    __match_args__ = ('io',)  #327 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #327 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #327 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #327 (line in Coconut source)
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



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('io',))  #342 (line in Coconut source)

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
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #362 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #362 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #362 (line in Coconut source)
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
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #376 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #376 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #376 (line in Coconut source)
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


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #425 (line in Coconut source)

@_coconut_tco  #425 (line in Coconut source)
def asTypeOf(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #425 (line in Coconut source)
    """
    asTypeOf :: a -> a -> a
    -- asTypeOf(x, y) is x, but with the placeholders pure(...), fail(...),
    --  mempty, and empty resolved to the type of y
    """  #430 (line in Coconut source)
    if (isinstance)(x, (Polymorphic, Generalizable)):  #431 (line in Coconut source)
        return _coconut_tail_call_of(_resolve)(x, y)  #432 (line in Coconut source)
    return x  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTypeOf)  #425 (line in Coconut source)


@_coconut_tco  #436 (line in Coconut source)
def _resolve(x: T.Any, y: T.Any, depth: int=0) -> T.Any:  #436 (line in Coconut source)
    while True:  #436 (line in Coconut source)
        if depth < _RESOLUTION_LIMIT and (isinstance)(x, Polymorphic) and not (isinstance)(y, Polymorphic):  #437 (line in Coconut source)
            try:  #438 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #438 (line in Coconut source)
            except _coconut.NameError:  #438 (line in Coconut source)
                _coconut_tre_check_0 = False  #438 (line in Coconut source)
            if _coconut_tre_check_0:  #438 (line in Coconut source)
                (x, y, depth,) = (x.resolve_as(y), y, depth + 1,)  #438 (line in Coconut source)
                continue  #438 (line in Coconut source)
            else:  #438 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.resolve_as(y), y, depth + 1)  #438 (line in Coconut source)

        if (isinstance)(x, Generalizable) and not (isinstance)(y, type(x)) and (defines)(y, "__lift__"):  #439 (line in Coconut source)
            try:  #440 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #440 (line in Coconut source)
            except _coconut.NameError:  #440 (line in Coconut source)
                _coconut_tre_check_0 = False  #440 (line in Coconut source)
            if _coconut_tre_check_0:  #440 (line in Coconut source)
                (x, y, depth,) = (x.generalize(), y, depth,)  #440 (line in Coconut source)
                continue  #440 (line in Coconut source)
            else:  #440 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.generalize(), y, depth)  #440 (line in Coconut source)

        return x  #441 (line in Coconut source)
        return None  #436 (line in Coconut source)


_coconut_recursive_func_0 = _resolve  #436 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve)  #436 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #444 (line in Coconut source)

def asActionOf(x: _coconut_typevar_A_2, example: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #444 (line in Coconut source)
    """asTypeOf, for running actions, where it's a mistake if x turns out to be something else."""  #445 (line in Coconut source)
    resolved = (asTypeOf)(x, example)  #446 (line in Coconut source)
    if (isinstance)(resolved, type(example)):  #447 (line in Coconut source)
        return resolved  #448 (line in Coconut source)
    hint = (  #449 (line in Coconut source)
        "an action of the monad inside a transformer needs lift or liftIO" if (defines)(resolved, "__bind__")  #450 (line in Coconut source)
        else (  #451 (line in Coconut source)
            "to make a plain value into an action, use pure(value); if it's the result of an await, await binds "  #452 (line in Coconut source)
            + "tighter than any operator, so put parentheses around all of the action, as in await (m `catch` f)"))  #453 (line in Coconut source)
    raise TypeError(f"expected an action of {type(example).__name__}, but got {resolved!r} ({hint})")  #456 (line in Coconut source)


# Functor:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asActionOf)  #444 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #462 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #462 (line in Coconut source)
class SupportsFmap(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #462 (line in Coconut source)
    """Anything with an __fmap__ method."""  #463 (line in Coconut source)
    def __fmap__(self, func: _coconut_typevar_F_0, /) -> _coconut_typevar_R_0:  #464 (line in Coconut source)
        return bot  #464 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #464 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #464 (line in Coconut source)

if TYPE_CHECKING:  #467 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #467 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #467 (line in Coconut source)
    _coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #467 (line in Coconut source)
    _coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #467 (line in Coconut source)
    @_coconut.typing.overload  #467 (line in Coconut source)
    @_coconut_tco  #467 (line in Coconut source)
    def fmap(func: _coconut_typevar_F_1, obj: SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #467 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #467 (line in Coconut source)

        if _coconut.bool():  #482 (line in Coconut source)
            raise _coconut.NotImplementedError  #482 (line in Coconut source)
        if _coconut.bool():  #483 (line in Coconut source)
            _coconut_case_obj_0 = _coconut_sentinel  #483 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #483 (line in Coconut source)
                raise _coconut.NotImplementedError  #483 (line in Coconut source)
        if _coconut.bool():  #486 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut_case_obj_1 = _coconut_sentinel  #486 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #486 (line in Coconut source)
        _coconut_case_item_8 = obj  #487 (line in Coconut source)
        if _coconut.bool():  #487 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_sentinel  #487 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #487 (line in Coconut source)
# (what a dict's keys(), values(), and items() give can't be made from anything else)
        _coconut_case_instance_0 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_0):  #489 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut_case_obj_3 = _coconut_sentinel  #489 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #489 (line in Coconut source)
# (Coconut's fmap maps a Mapping's items and rebuilds it; Haskell's maps its values)
        _coconut_case_instance_1 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_1):  #491 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut_case_obj_4 = _coconut_sentinel  #491 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #491 (line in Coconut source)
                raise _coconut.NotImplementedError  #491 (line in Coconut source)
        raise _coconut.NotImplementedError  #492 (line in Coconut source)
    @_coconut.typing.overload  #467 (line in Coconut source)
    @_coconut_tco  #467 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #467 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #467 (line in Coconut source)

        if _coconut.bool():  #482 (line in Coconut source)
            raise _coconut.NotImplementedError  #482 (line in Coconut source)
        if _coconut.bool():  #483 (line in Coconut source)
            _coconut_case_obj_0 = _coconut_sentinel  #483 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #483 (line in Coconut source)
                raise _coconut.NotImplementedError  #483 (line in Coconut source)
        if _coconut.bool():  #486 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut_case_obj_1 = _coconut_sentinel  #486 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #486 (line in Coconut source)
        _coconut_case_item_9 = obj  #487 (line in Coconut source)
        if _coconut.bool():  #487 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_sentinel  #487 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #487 (line in Coconut source)

        _coconut_case_instance_2 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_2):  #489 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut_case_obj_3 = _coconut_sentinel  #489 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #489 (line in Coconut source)

        _coconut_case_instance_3 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_3):  #491 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut_case_obj_4 = _coconut_sentinel  #491 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #491 (line in Coconut source)
                raise _coconut.NotImplementedError  #491 (line in Coconut source)
        raise _coconut.NotImplementedError  #492 (line in Coconut source)
    @_coconut.typing.overload  #467 (line in Coconut source)
    @_coconut_tco  #467 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Sequence[_coconut_typevar_A_3]) -> _coconut.typing.Sequence[_coconut_typevar_B_0]:  #467 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #467 (line in Coconut source)

        if _coconut.bool():  #482 (line in Coconut source)
            raise _coconut.NotImplementedError  #482 (line in Coconut source)
        if _coconut.bool():  #483 (line in Coconut source)
            _coconut_case_obj_0 = obj  #483 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #483 (line in Coconut source)
                raise _coconut.NotImplementedError  #483 (line in Coconut source)
        if _coconut.bool():  #486 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut_case_obj_1 = obj  #486 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #486 (line in Coconut source)
        _coconut_case_item_10 = obj  #487 (line in Coconut source)
        if _coconut.bool():  #487 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_case_item_10  #487 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #487 (line in Coconut source)

        _coconut_case_instance_4 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_4):  #489 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut_case_obj_3 = obj  #489 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #489 (line in Coconut source)

        _coconut_case_instance_5 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_5):  #491 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut_case_obj_4 = obj  #491 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #491 (line in Coconut source)
                raise _coconut.NotImplementedError  #491 (line in Coconut source)
        raise _coconut.NotImplementedError  #492 (line in Coconut source)
    @_coconut.typing.overload  #467 (line in Coconut source)
    @_coconut_tco  #467 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[str], str], obj: str) -> str:  #467 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #467 (line in Coconut source)

        if _coconut.bool():  #482 (line in Coconut source)
            raise _coconut.NotImplementedError  #482 (line in Coconut source)
        if _coconut.bool():  #483 (line in Coconut source)
            _coconut_case_obj_0 = obj  #483 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #483 (line in Coconut source)
                raise _coconut.NotImplementedError  #483 (line in Coconut source)
        if _coconut.bool():  #486 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut_case_obj_1 = obj  #486 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #486 (line in Coconut source)
        _coconut_case_item_11 = obj  #487 (line in Coconut source)
        if _coconut.bool():  #487 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_case_item_11  #487 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #487 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_6):  #489 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut_case_obj_3 = obj  #489 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #489 (line in Coconut source)

        _coconut_case_instance_7 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_7):  #491 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut_case_obj_4 = obj  #491 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #491 (line in Coconut source)
                raise _coconut.NotImplementedError  #491 (line in Coconut source)
        raise _coconut.NotImplementedError  #492 (line in Coconut source)
    @_coconut.typing.overload  #467 (line in Coconut source)
    @_coconut_tco  #467 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: T.Tuple[_coconut_typevar_A_3, ...]) -> T.Tuple[_coconut_typevar_B_0, ...]:  #467 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #467 (line in Coconut source)

        if _coconut.bool():  #482 (line in Coconut source)
            raise _coconut.NotImplementedError  #482 (line in Coconut source)
        if _coconut.bool():  #483 (line in Coconut source)
            _coconut_case_obj_0 = _coconut_sentinel  #483 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #483 (line in Coconut source)
                raise _coconut.NotImplementedError  #483 (line in Coconut source)
        if _coconut.bool():  #486 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut_case_obj_1 = _coconut_sentinel  #486 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #486 (line in Coconut source)
        _coconut_case_item_12 = obj  #487 (line in Coconut source)
        if _coconut.bool():  #487 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_sentinel  #487 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #487 (line in Coconut source)

        _coconut_case_instance_8 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_8):  #489 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut_case_obj_3 = _coconut_sentinel  #489 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #489 (line in Coconut source)

        _coconut_case_instance_9 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_9):  #491 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut_case_obj_4 = _coconut_sentinel  #491 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #491 (line in Coconut source)
                raise _coconut.NotImplementedError  #491 (line in Coconut source)
        raise _coconut.NotImplementedError  #492 (line in Coconut source)
    @_coconut.typing.overload  #467 (line in Coconut source)
    @_coconut_tco  #467 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #467 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #467 (line in Coconut source)

        if _coconut.bool():  #482 (line in Coconut source)
            raise _coconut.NotImplementedError  #482 (line in Coconut source)
        if _coconut.bool():  #483 (line in Coconut source)
            _coconut_case_obj_0 = obj  #483 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #483 (line in Coconut source)
                raise _coconut.NotImplementedError  #483 (line in Coconut source)
        if _coconut.bool():  #486 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut_case_obj_1 = obj  #486 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #486 (line in Coconut source)
        _coconut_case_item_13 = obj  #487 (line in Coconut source)
        if _coconut.bool():  #487 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_case_item_13  #487 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #487 (line in Coconut source)

        _coconut_case_instance_10 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_10):  #489 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut_case_obj_3 = obj  #489 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #489 (line in Coconut source)

        _coconut_case_instance_11 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_11):  #491 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut_case_obj_4 = obj  #491 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #491 (line in Coconut source)
                raise _coconut.NotImplementedError  #491 (line in Coconut source)
        raise _coconut.NotImplementedError  #492 (line in Coconut source)
    @_coconut.typing.overload  #467 (line in Coconut source)
    @_coconut_tco  #467 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Callable[..., _coconut_typevar_A_3]) -> _coconut.typing.Callable[..., _coconut_typevar_B_0]:  #467 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #467 (line in Coconut source)

        if _coconut.bool():  #482 (line in Coconut source)
            raise _coconut.NotImplementedError  #482 (line in Coconut source)
        if _coconut.bool():  #483 (line in Coconut source)
            _coconut_case_obj_0 = obj  #483 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #483 (line in Coconut source)
                raise _coconut.NotImplementedError  #483 (line in Coconut source)
        if _coconut.bool():  #486 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut_case_obj_1 = obj  #486 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #486 (line in Coconut source)
        _coconut_case_item_14 = obj  #487 (line in Coconut source)
        if _coconut.bool():  #487 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_case_item_14  #487 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #487 (line in Coconut source)

        _coconut_case_instance_12 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_12):  #489 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut_case_obj_3 = obj  #489 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #489 (line in Coconut source)

        _coconut_case_instance_13 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_13):  #491 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut_case_obj_4 = obj  #491 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #491 (line in Coconut source)
                raise _coconut.NotImplementedError  #491 (line in Coconut source)
        raise _coconut.NotImplementedError  #492 (line in Coconut source)
    @_coconut.typing.overload  #467 (line in Coconut source)
    @_coconut_tco  #467 (line in Coconut source)
    def fmap(func: T.Any, obj: T.Any) -> T.Any:  #467 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #467 (line in Coconut source)

        _coconut_case_item_15 = obj  #482 (line in Coconut source)
        if _coconut.bool():  #482 (line in Coconut source)
            raise _coconut.NotImplementedError  #482 (line in Coconut source)
        _coconut_case_item_16 = obj  #483 (line in Coconut source)
        if _coconut.bool():  #483 (line in Coconut source)
            _coconut_case_obj_0 = _coconut_sentinel  #483 (line in Coconut source)
            _coconut_case_func_0 = func  #483 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #483 (line in Coconut source)
                raise _coconut.NotImplementedError  #483 (line in Coconut source)
        _coconut_case_item_17 = obj  #486 (line in Coconut source)
        if _coconut.bool():  #486 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #486 (line in Coconut source)
            _coconut_case_obj_1 = _coconut_sentinel  #486 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #486 (line in Coconut source)
        _coconut_case_item_18 = obj  #487 (line in Coconut source)
        if _coconut.bool():  #487 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #487 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_sentinel  #487 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #487 (line in Coconut source)

        _coconut_case_instance_14 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_14):  #489 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #489 (line in Coconut source)
            _coconut_case_obj_3 = _coconut_sentinel  #489 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #489 (line in Coconut source)

        _coconut_case_item_19 = obj  #491 (line in Coconut source)
        _coconut_case_instance_15 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
        if _coconut.bool():  #491 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #491 (line in Coconut source)
            _coconut_case_obj_4 = _coconut_sentinel  #491 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_19, _coconut_case_instance_15)  #491 (line in Coconut source)
            _coconut_case_func_1 = func  #491 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #491 (line in Coconut source)
                raise _coconut.NotImplementedError  #491 (line in Coconut source)
        raise _coconut.NotImplementedError  #492 (line in Coconut source)
    @_coconut_tco  #467 (line in Coconut source)
    def fmap(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #467 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #467 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #467 (line in Coconut source)
else:  #467 (line in Coconut source)
    @_coconut_tco  #467 (line in Coconut source)
    @_coconut_match_params(('0 func, obj', '1 _coconut_match_arg_0, obj'))  #472 (line in Coconut source)
    def fmap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #467 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #467 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #467 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #467 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #467 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #467 (line in Coconut source)
        if not _coconut_match_check_5:  #482 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #482 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #482 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #482 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #482 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_41  #482 (line in Coconut source)
                if (declares)(_coconut_match_temp_42, "__fmap__"):  #482 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_42  #482 (line in Coconut source)
                    if not _coconut_match_kwargs:  #482 (line in Coconut source)
                        _coconut_match_check_5 = True  #482 (line in Coconut source)
            if _coconut_match_check_5:  #482 (line in Coconut source)
                func = _coconut_match_set_name_func  #482 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #482 (line in Coconut source)

                return _coconut_tail_call_of(method(obj, "__fmap__"))(func)  #482 (line in Coconut source)

        if not _coconut_match_check_5:  #483 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #483 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #483 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #483 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #483 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_43  #483 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_44):  #483 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_44  #483 (line in Coconut source)
                    if not _coconut_match_kwargs:  #483 (line in Coconut source)
                        _coconut_match_check_5 = True  #483 (line in Coconut source)
            if _coconut_match_check_5:  #483 (line in Coconut source)
                func = _coconut_match_set_name_func  #483 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #483 (line in Coconut source)
                if not (defines)(obj, "__fmap__"):  #483 (line in Coconut source)
# (a String is a list of Chars, so this gives back a str only for Char results,
                    return _coconut_forward_compose(obj, func)  #483 (line in Coconut source)

#  where Coconut's fmap would join longer strs or raise on anything else)
                else:  #483 (line in Coconut source)
                    _coconut_match_check_5 = False  #483 (line in Coconut source)

        if not _coconut_match_check_5:  #486 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #486 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #486 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #486 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #486 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_45  #486 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_46, (str, bytes, bytearray)):  #486 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_46  #486 (line in Coconut source)
                    if not _coconut_match_kwargs:  #486 (line in Coconut source)
                        _coconut_match_check_5 = True  #486 (line in Coconut source)
            if _coconut_match_check_5:  #486 (line in Coconut source)
                func = _coconut_match_set_name_func  #486 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #486 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(obj, map(func, obj))  #486 (line in Coconut source)

        if not _coconut_match_check_5:  #487 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #487 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #487 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #487 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_47  #487 (line in Coconut source)
                if not _coconut_match_kwargs:  #487 (line in Coconut source)
                    _coconut_match_check_5 = True  #487 (line in Coconut source)
            if _coconut_match_check_5:  #487 (line in Coconut source)
                _coconut_match_check_5 = False  #487 (line in Coconut source)
                if not _coconut_match_check_5:  #487 (line in Coconut source)
                    if _coconut_match_temp_47 is None:  #487 (line in Coconut source)
                        _coconut_match_check_5 = True  #487 (line in Coconut source)

                if not _coconut_match_check_5:  #487 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_47, (int, float, complex)):  #487 (line in Coconut source)
                        _coconut_match_check_5 = True  #487 (line in Coconut source)


            if _coconut_match_check_5:  #487 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #487 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Functor", obj)  #487 (line in Coconut source)


        if not _coconut_match_check_5:  #489 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #489 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #489 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #489 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #489 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_48  #489 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_49, _MappingView):  #489 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_49  #489 (line in Coconut source)
                    if not _coconut_match_kwargs:  #489 (line in Coconut source)
                        _coconut_match_check_5 = True  #489 (line in Coconut source)
            if _coconut_match_check_5:  #489 (line in Coconut source)
                func = _coconut_match_set_name_func  #489 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #489 (line in Coconut source)

                return list(map(func, obj))  #489 (line in Coconut source)


        if not _coconut_match_check_5:  #491 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #491 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #491 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #491 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #491 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_50  #491 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_51, _Mapping):  #491 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_51  #491 (line in Coconut source)
                    if not _coconut_match_kwargs:  #491 (line in Coconut source)
                        _coconut_match_check_5 = True  #491 (line in Coconut source)
            if _coconut_match_check_5:  #491 (line in Coconut source)
                func = _coconut_match_set_name_func  #491 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #491 (line in Coconut source)
                if not (defines)(obj, "__fmap__"):  #491 (line in Coconut source)

                    if TYPE_CHECKING:  #492 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #492 (line in Coconut source)
                    else:  #492 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #492 (line in Coconut source)
                        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #492 (line in Coconut source)
                            _coconut_match_check_6 = False  #492 (line in Coconut source)
                            if TYPE_CHECKING:  #492 (line in Coconut source)
                                _coconut_match_set_name_k = _coconut_sentinel  #492 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_sentinel  #492 (line in Coconut source)
                                k = _coconut_sentinel  #492 (line in Coconut source)
                                v = _coconut_sentinel  #492 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #492 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #492 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #492 (line in Coconut source)
                                _coconut_match_temp_52 = _coconut_match_args[0]  #492 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_52) == 2):  #492 (line in Coconut source)
                                    _coconut_match_set_name_k = _coconut_match_temp_52[0]  #492 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_52[1]  #492 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #492 (line in Coconut source)
                                        _coconut_match_check_6 = True  #492 (line in Coconut source)
                            if _coconut_match_check_6:  #492 (line in Coconut source)
                                k = _coconut_match_set_name_k  #492 (line in Coconut source)
                                v = _coconut_match_set_name_v  #492 (line in Coconut source)
                            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #492 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, obj `isinstance` _Mapping if not obj `defines` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #492 (line in Coconut source)
                            if _coconut_match_check_6 is False:  #492 (line in Coconut source)
                                raise _coconut_FunctionMatchError('case(func, obj `isinstance` _Mapping if not obj `defines` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)', _coconut_match_args, _coconut_match_kwargs)  #492 (line in Coconut source)
                            return (k, func(v))  #492 (line in Coconut source)

                    return _coconut_tail_call_of(_builtin_fmap)((((lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), obj)  #491 (line in Coconut source)
                else:  #491 (line in Coconut source)
                    _coconut_match_check_5 = False  #491 (line in Coconut source)

        if not _coconut_match_check_5:  #492 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #492 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #492 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #492 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #492 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_53  #492 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_54  #492 (line in Coconut source)
                if not _coconut_match_kwargs:  #492 (line in Coconut source)
                    _coconut_match_check_5 = True  #492 (line in Coconut source)
            if _coconut_match_check_5:  #492 (line in Coconut source)
                func = _coconut_match_set_name_func  #492 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #492 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_fmap)(func, obj)  #492 (line in Coconut source)



        if _coconut_match_check_5 is False:  #467 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\fmap[A, B, R, F]:', _coconut_match_args, _coconut_match_kwargs)  #467 (line in Coconut source)




@_coconut_tco  #495 (line in Coconut source)
def fmapConst(x: T.Any, obj: T.Any) -> T.Any:  #495 (line in Coconut source)
    """
    fmapConst :: Functor f => a -> f b -> f a
    fmapConst = (<$)
    """  #499 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(x), obj)  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConst)  #495 (line in Coconut source)


@_coconut_tco  #503 (line in Coconut source)
def fmapFlipped(obj: T.Any, func: T.Any) -> T.Any:  #503 (line in Coconut source)
    """
    import Data.Functor
    fmapFlipped :: Functor f => f a -> (a -> b) -> f b
    fmapFlipped = (<&>)
    """  #508 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, obj)  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapFlipped)  #503 (line in Coconut source)


@_coconut_tco  #512 (line in Coconut source)
def fmapConstFlipped(obj: T.Any, x: T.Any) -> T.Any:  #512 (line in Coconut source)
    """
    import Data.Functor
    fmapConstFlipped :: Functor f => f a -> b -> f b
    fmapConstFlipped = ($>)
    """  #517 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)(x, obj)  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConstFlipped)  #512 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def void(obj: T.Any) -> T.Any:  #521 (line in Coconut source)
    """
    import Data.Functor
    void :: Functor f => f a -> f ()
    """  #525 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)((), obj)  #526 (line in Coconut source)


# Applicative:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(void)  #521 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def ap(fs: T.Any, xs: T.Any) -> T.Any:  #532 (line in Coconut source)
    """
    ap :: Applicative f => f (a -> b) -> f a -> f b
    ap = (<*>)
    -- ap is overridden by the __ap__ method;
    --  the default implementation uses bind and fmap
    """  #538 (line in Coconut source)
    if (isinstance)(fs, Generalizable) and (defines)(fs, "__ap__"):  #539 (line in Coconut source)
        return _coconut_tail_call_of(method(fs, "__ap__"))(xs)  #540 (line in Coconut source)
    if (isinstance)(fs, Generalizable) or (isinstance)(xs, Generalizable):  #541 (line in Coconut source)
# (a placeholder shouldn't resolve to these, since the result might be in a transformer)
        return _coconut_tail_call_of((bind))(fs, (lambda f: fmap(f, xs)))  #543 (line in Coconut source)
    resolved_fs = (asTypeOf)(fs, xs)  #544 (line in Coconut source)
    resolved_xs = (asTypeOf)(xs, resolved_fs)  #545 (line in Coconut source)
    if (defines)(resolved_fs, "__ap__"):  #546 (line in Coconut source)
        return _coconut_tail_call_of(method(resolved_fs, "__ap__"))(resolved_xs)  #547 (line in Coconut source)
    return _coconut_tail_call_of((bind))(resolved_fs, (lambda f: fmap(f, resolved_xs)))  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap)  #532 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #551 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #551 (line in Coconut source)

@_coconut_tco  #551 (line in Coconut source)
def liftA(func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_1], xs: T.Any) -> T.Any:  #551 (line in Coconut source)
    """
    liftA :: Applicative f => (a -> b) -> f a -> f b
    """  #554 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, xs)  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA)  #551 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #558 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #558 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #558 (line in Coconut source)

@_coconut_tco  #558 (line in Coconut source)
def liftA2(func: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_B_2], _coconut_typevar_C_0], xs: T.Any, ys: T.Any) -> T.Any:  #558 (line in Coconut source)
    """
    liftA2 :: Applicative f => (a -> b -> c) -> f a -> f b -> f c
    -- func should be a two-argument (uncurried) function
    """  #562 (line in Coconut source)
    return _coconut_tail_call_of((ap))(fmap(_coconut_partial(_coconut_partial, func), xs), ys)  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2)  #558 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #566 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #566 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #566 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #566 (line in Coconut source)

@_coconut_tco  #566 (line in Coconut source)
def liftA3(func: _coconut.typing.Callable[[_coconut_typevar_A_6, _coconut_typevar_B_3, _coconut_typevar_C_1], _coconut_typevar_D_0], xs: T.Any, ys: T.Any, zs: T.Any) -> T.Any:  #566 (line in Coconut source)
    """
    liftA3 :: Applicative f => (a -> b -> c -> d) -> f a -> f b -> f c -> f d
    """  #569 (line in Coconut source)
    return _coconut_tail_call_of((ap))((ap)(fmap(lambda x: lambda y: lambda z: func(x, y, z), xs), ys), zs)  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA3)  #566 (line in Coconut source)


@_coconut_tco  #573 (line in Coconut source)
def seqAr(xs: T.Any, ys: T.Any) -> T.Any:  #573 (line in Coconut source)
    """
    seqAr :: Applicative f => f a -> f b -> f b
    seqAr = (*>)
    """  #577 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda _, y: y, xs, ys)  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAr)  #573 (line in Coconut source)


@_coconut_tco  #581 (line in Coconut source)
def seqAl(xs: T.Any, ys: T.Any) -> T.Any:  #581 (line in Coconut source)
    """
    seqAl :: Applicative f => f a -> f b -> f a
    seqAl = (<*)
    """  #585 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda x, _: x, xs, ys)  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAl)  #581 (line in Coconut source)


@_coconut_tco  #589 (line in Coconut source)
def _apply_to(x: T.Any, f: T.Any) -> T.Any:  #589 (line in Coconut source)
    return _coconut_tail_call_of(f)(x)  #589 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_to)  #589 (line in Coconut source)


@_coconut_tco  #592 (line in Coconut source)
def apFlipped(xs: T.Any, fs: T.Any) -> T.Any:  #592 (line in Coconut source)
    """
    apFlipped :: Applicative f => f a -> f (a -> b) -> f b
    apFlipped = (<**>)
    """  #596 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(_apply_to, xs, fs)  #597 (line in Coconut source)


# Monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apFlipped)  #592 (line in Coconut source)


_coconut_typevar_F_2 = _coconut.typing.TypeVar("_coconut_typevar_F_2", infer_variance=True)  #603 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #603 (line in Coconut source)
class SupportsBind(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_2, _coconut_typevar_R_2]):  #603 (line in Coconut source)
    """Anything with a __bind__ method."""  #604 (line in Coconut source)
    def __bind__(self, func: _coconut_typevar_F_2, /) -> _coconut_typevar_R_2:  #605 (line in Coconut source)
        return bot  #605 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #605 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #605 (line in Coconut source)

def _flat_items(m: T.Any, func: T.Any) -> T.Iterator[T.Any]:  #608 (line in Coconut source)
    return (y for x in m for y in (_foldable_items)(((asTypeOf)(func(x), m))))  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat_items)  #608 (line in Coconut source)


@_coconut_tco  #612 (line in Coconut source)
def _foldable_items(xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #612 (line in Coconut source)
    if (defines)(xs, "__toList__"):  #613 (line in Coconut source)
        return _coconut_tail_call_of(method(xs, "__toList__"))()  #613 (line in Coconut source)
    return xs  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldable_items)  #612 (line in Coconut source)


def _resolving(func: T.Any, m: T.Any) -> T.Any:  #616 (line in Coconut source)
    """func, with the placeholders that it returns resolved against m (a lambda is quicker to make than a composition)."""  #617 (line in Coconut source)
    return lambda x: (asTypeOf)(func(x), m)  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolving)  #616 (line in Coconut source)


if TYPE_CHECKING:  #621 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #621 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #621 (line in Coconut source)
    _coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #621 (line in Coconut source)
    _coconut_typevar_F_3 = _coconut.typing.TypeVar("_coconut_typevar_F_3", infer_variance=True)  #621 (line in Coconut source)
    @_coconut.typing.overload  #621 (line in Coconut source)
    @_coconut_tco  #621 (line in Coconut source)
    def bind(m: SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], func: _coconut_typevar_F_3) -> _coconut_typevar_R_3:  #621 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #621 (line in Coconut source)

        _coconut_case_instance_16 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #633 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_16):  #633 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Polymorphic) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #633 (line in Coconut source)
            _coconut_case_m_0 = m  #633 (line in Coconut source)
            if (defines)(_coconut_case_m_0, "__bind__"):  #633 (line in Coconut source)
                raise _coconut.NotImplementedError  #633 (line in Coconut source)
        _coconut_case_instance_17 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #636 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_17):  #636 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #636 (line in Coconut source)
            _coconut_case_m_1 = _coconut_sentinel  #636 (line in Coconut source)
            return _coconut_case_m_1.__bind__(func)  #636 (line in Coconut source)
# (the other cases resolve func's placeholders, like pure(x), against m)
        if _coconut.bool():  #638 (line in Coconut source)
            raise _coconut.NotImplementedError  #638 (line in Coconut source)
        if _coconut.bool():  #639 (line in Coconut source)
            raise _coconut.NotImplementedError  #639 (line in Coconut source)
        if _coconut.bool():  #640 (line in Coconut source)
            raise _coconut.NotImplementedError  #640 (line in Coconut source)
        if _coconut.bool():  #641 (line in Coconut source)
            raise _coconut.NotImplementedError  #641 (line in Coconut source)
        _coconut_case_instance_18 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #642 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_18):  #642 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #642 (line in Coconut source)
            _coconut_case_m_2 = _coconut_sentinel  #642 (line in Coconut source)
            return _flat_items(_coconut_case_m_2, func)  #642 (line in Coconut source)
        _coconut_case_instance_19 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #643 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_19):  #643 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #643 (line in Coconut source)
            _coconut_case_m_3 = _coconut_sentinel  #643 (line in Coconut source)
            return rebuild(_coconut_case_m_3, _flat_items(_coconut_case_m_3, func))  #643 (line in Coconut source)
        raise _coconut.NotImplementedError  #644 (line in Coconut source)
    @_coconut.typing.overload  #621 (line in Coconut source)
    @_coconut_tco  #621 (line in Coconut source)
    def bind(m: _coconut.typing.Sequence[_coconut_typevar_A_7], func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut.typing.Sequence[_coconut_typevar_B_4]]) -> _coconut.typing.Sequence[_coconut_typevar_B_4]:  #621 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #621 (line in Coconut source)

        _coconut_case_instance_20 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #633 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_20):  #633 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Polymorphic) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #633 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #633 (line in Coconut source)
            _coconut_case_m_0 = m  #633 (line in Coconut source)
            if (defines)(_coconut_case_m_0, "__bind__"):  #633 (line in Coconut source)
                raise _coconut.NotImplementedError  #633 (line in Coconut source)
        _coconut_case_instance_21 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #636 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_21):  #636 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #636 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #636 (line in Coconut source)
            _coconut_case_m_1 = m  #636 (line in Coconut source)
            return _coconut_case_m_1.__bind__(func)  #636 (line in Coconut source)

        if _coconut.bool():  #638 (line in Coconut source)
            raise _coconut.NotImplementedError  #638 (line in Coconut source)
        if _coconut.bool():  #639 (line in Coconut source)
            raise _coconut.NotImplementedError  #639 (line in Coconut source)
        if _coconut.bool():  #640 (line in Coconut source)
            raise _coconut.NotImplementedError  #640 (line in Coconut source)
        if _coconut.bool():  #641 (line in Coconut source)
            raise _coconut.NotImplementedError  #641 (line in Coconut source)
        _coconut_case_instance_22 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #642 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_22):  #642 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #642 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #642 (line in Coconut source)
            _coconut_case_m_2 = m  #642 (line in Coconut source)
            return _flat_items(_coconut_case_m_2, func)  #642 (line in Coconut source)
        _coconut_case_instance_23 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #643 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_23):  #643 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #643 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #643 (line in Coconut source)
            _coconut_case_m_3 = m  #643 (line in Coconut source)
            return rebuild(_coconut_case_m_3, _flat_items(_coconut_case_m_3, func))  #643 (line in Coconut source)
        raise _coconut.NotImplementedError  #644 (line in Coconut source)
    @_coconut.typing.overload  #621 (line in Coconut source)
    @_coconut_tco  #621 (line in Coconut source)
    def bind(m: T.Tuple[_coconut_typevar_A_7, ...], func: _coconut.typing.Callable[[_coconut_typevar_A_7], T.Tuple[_coconut_typevar_B_4, ...]]) -> T.Tuple[_coconut_typevar_B_4, ...]:  #621 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #621 (line in Coconut source)

        _coconut_case_instance_24 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #633 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_24):  #633 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Polymorphic) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #633 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #633 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #633 (line in Coconut source)
            _coconut_case_m_0 = m  #633 (line in Coconut source)
            if (defines)(_coconut_case_m_0, "__bind__"):  #633 (line in Coconut source)
                raise _coconut.NotImplementedError  #633 (line in Coconut source)
        _coconut_case_instance_25 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #636 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_25):  #636 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #636 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #636 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #636 (line in Coconut source)
            _coconut_case_m_1 = _coconut_sentinel  #636 (line in Coconut source)
            return _coconut_case_m_1.__bind__(func)  #636 (line in Coconut source)

        if _coconut.bool():  #638 (line in Coconut source)
            raise _coconut.NotImplementedError  #638 (line in Coconut source)
        if _coconut.bool():  #639 (line in Coconut source)
            raise _coconut.NotImplementedError  #639 (line in Coconut source)
        if _coconut.bool():  #640 (line in Coconut source)
            raise _coconut.NotImplementedError  #640 (line in Coconut source)
        if _coconut.bool():  #641 (line in Coconut source)
            raise _coconut.NotImplementedError  #641 (line in Coconut source)
        _coconut_case_instance_26 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #642 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_26):  #642 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #642 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #642 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #642 (line in Coconut source)
            _coconut_case_m_2 = _coconut_sentinel  #642 (line in Coconut source)
            return _flat_items(_coconut_case_m_2, func)  #642 (line in Coconut source)
        _coconut_case_instance_27 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #643 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_27):  #643 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #643 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #643 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #643 (line in Coconut source)
            _coconut_case_m_3 = _coconut_sentinel  #643 (line in Coconut source)
            return rebuild(_coconut_case_m_3, _flat_items(_coconut_case_m_3, func))  #643 (line in Coconut source)
        raise _coconut.NotImplementedError  #644 (line in Coconut source)
    @_coconut.typing.overload  #621 (line in Coconut source)
    @_coconut_tco  #621 (line in Coconut source)
    def bind(m: T.Any, func: T.Any) -> T.Any:  #621 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #621 (line in Coconut source)

        _coconut_case_item_20 = m  #633 (line in Coconut source)
        _coconut_case_instance_28 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #633 (line in Coconut source)
        if _coconut.bool():  #633 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Polymorphic) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #633 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #633 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #633 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #633 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_20, _coconut_case_instance_28)  #633 (line in Coconut source)
            _coconut_case_m_0 = _coconut_case_item_20  #633 (line in Coconut source)
            _coconut_case_func_2 = func  #633 (line in Coconut source)
            if (defines)(_coconut_case_m_0, "__bind__"):  #633 (line in Coconut source)
                raise _coconut.NotImplementedError  #633 (line in Coconut source)
        _coconut_case_instance_29 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #636 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_29):  #636 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #636 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #636 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #636 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #636 (line in Coconut source)
            _coconut_case_m_1 = _coconut_sentinel  #636 (line in Coconut source)
            return _coconut_case_m_1.__bind__(func)  #636 (line in Coconut source)

        _coconut_case_item_21 = m  #638 (line in Coconut source)
        if _coconut.bool():  #638 (line in Coconut source)
            raise _coconut.NotImplementedError  #638 (line in Coconut source)
        _coconut_case_item_22 = m  #639 (line in Coconut source)
        if _coconut.bool():  #639 (line in Coconut source)
            raise _coconut.NotImplementedError  #639 (line in Coconut source)
        _coconut_case_item_23 = m  #640 (line in Coconut source)
        if _coconut.bool():  #640 (line in Coconut source)
            raise _coconut.NotImplementedError  #640 (line in Coconut source)
        _coconut_case_item_24 = m  #641 (line in Coconut source)
        if _coconut.bool():  #641 (line in Coconut source)
            raise _coconut.NotImplementedError  #641 (line in Coconut source)
        _coconut_case_instance_30 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #642 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_30):  #642 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #642 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #642 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #642 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #642 (line in Coconut source)
            _coconut_case_m_2 = _coconut_sentinel  #642 (line in Coconut source)
            return _flat_items(_coconut_case_m_2, func)  #642 (line in Coconut source)
        _coconut_case_instance_31 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #643 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_31):  #643 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #643 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #643 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #643 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #643 (line in Coconut source)
            _coconut_case_m_3 = _coconut_sentinel  #643 (line in Coconut source)
            return rebuild(_coconut_case_m_3, _flat_items(_coconut_case_m_3, func))  #643 (line in Coconut source)
        raise _coconut.NotImplementedError  #644 (line in Coconut source)
    @_coconut_tco  #621 (line in Coconut source)
    def bind(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #621 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #621 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #621 (line in Coconut source)
else:  #621 (line in Coconut source)
    @_coconut_tco  #621 (line in Coconut source)
    @_coconut_match_params('0 m, func')  #628 (line in Coconut source)
    def bind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #621 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #621 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #621 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #621 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #621 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #621 (line in Coconut source)
        if not _coconut_match_check_7:  #633 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #633 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #633 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #633 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #633 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_55, Polymorphic):  #633 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_55  #633 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_56  #633 (line in Coconut source)
                    if not _coconut_match_kwargs:  #633 (line in Coconut source)
                        _coconut_match_check_7 = True  #633 (line in Coconut source)
            if _coconut_match_check_7:  #633 (line in Coconut source)
                m = _coconut_match_set_name_m  #633 (line in Coconut source)
                func = _coconut_match_set_name_func  #633 (line in Coconut source)
                if (defines)(m, "__bind__"):  #633 (line in Coconut source)
# (these resolve func's placeholders themselves, since func might return an
                    return _coconut_tail_call_of(method(m, "__bind__"))(func)  #633 (line in Coconut source)

#  action of a monad transformer)
                else:  #633 (line in Coconut source)
                    _coconut_match_check_7 = False  #633 (line in Coconut source)

        if not _coconut_match_check_7:  #636 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #636 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #636 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #636 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #636 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_57, Generalizable):  #636 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_57  #636 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_58  #636 (line in Coconut source)
                    if not _coconut_match_kwargs:  #636 (line in Coconut source)
                        _coconut_match_check_7 = True  #636 (line in Coconut source)
            if _coconut_match_check_7:  #636 (line in Coconut source)
                m = _coconut_match_set_name_m  #636 (line in Coconut source)
                func = _coconut_match_set_name_func  #636 (line in Coconut source)

                return _coconut_tail_call_of(m.__bind__)(func)  #636 (line in Coconut source)


        if not _coconut_match_check_7:  #638 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #638 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #638 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #638 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #638 (line in Coconut source)
                if (defines)(_coconut_match_temp_59, "__bind__"):  #638 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_59  #638 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_60  #638 (line in Coconut source)
                    if not _coconut_match_kwargs:  #638 (line in Coconut source)
                        _coconut_match_check_7 = True  #638 (line in Coconut source)
            if _coconut_match_check_7:  #638 (line in Coconut source)
                m = _coconut_match_set_name_m  #638 (line in Coconut source)
                func = _coconut_match_set_name_func  #638 (line in Coconut source)

                return _coconut_tail_call_of(method(m, "__bind__"))(_resolving(func, m))  #638 (line in Coconut source)

        if not _coconut_match_check_7:  #639 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #639 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #639 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #639 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #639 (line in Coconut source)
                if (defines)(_coconut_match_temp_61, "__join__"):  #639 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_61  #639 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_62  #639 (line in Coconut source)
                    if not _coconut_match_kwargs:  #639 (line in Coconut source)
                        _coconut_match_check_7 = True  #639 (line in Coconut source)
            if _coconut_match_check_7:  #639 (line in Coconut source)
                m = _coconut_match_set_name_m  #639 (line in Coconut source)
                func = _coconut_match_set_name_func  #639 (line in Coconut source)

                return _coconut_tail_call_of(method(fmap(_resolving(func, m), m), "__join__"))()  #639 (line in Coconut source)

        if not _coconut_match_check_7:  #640 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #640 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #640 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #640 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #640 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_63):  #640 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_63  #640 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_64  #640 (line in Coconut source)
                    if not _coconut_match_kwargs:  #640 (line in Coconut source)
                        _coconut_match_check_7 = True  #640 (line in Coconut source)
            if _coconut_match_check_7:  #640 (line in Coconut source)
                m = _coconut_match_set_name_m  #640 (line in Coconut source)
                func = _coconut_match_set_name_func  #640 (line in Coconut source)

                return _coconut_tail_call_of(m.and_then)(_resolving(func, m))  #640 (line in Coconut source)

        if not _coconut_match_check_7:  #641 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #641 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #641 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #641 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #641 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_65):  #641 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_65  #641 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_66  #641 (line in Coconut source)
                    if not _coconut_match_kwargs:  #641 (line in Coconut source)
                        _coconut_match_check_7 = True  #641 (line in Coconut source)
            if _coconut_match_check_7:  #641 (line in Coconut source)
                m = _coconut_match_set_name_m  #641 (line in Coconut source)
                func = _coconut_match_set_name_func  #641 (line in Coconut source)

                return lambda r: func(m(r))(r)  #641 (line in Coconut source)

        if not _coconut_match_check_7:  #642 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #642 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #642 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #642 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #642 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_67, _Iterator):  #642 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_67  #642 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_68  #642 (line in Coconut source)
                    if not _coconut_match_kwargs:  #642 (line in Coconut source)
                        _coconut_match_check_7 = True  #642 (line in Coconut source)
            if _coconut_match_check_7:  #642 (line in Coconut source)
                m = _coconut_match_set_name_m  #642 (line in Coconut source)
                func = _coconut_match_set_name_func  #642 (line in Coconut source)

                return _coconut_tail_call_of(_flat_items)(m, func)  #642 (line in Coconut source)

        if not _coconut_match_check_7:  #643 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #643 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #643 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #643 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #643 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_69, _Iterable):  #643 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_69  #643 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_70  #643 (line in Coconut source)
                    if not _coconut_match_kwargs:  #643 (line in Coconut source)
                        _coconut_match_check_7 = True  #643 (line in Coconut source)
            if _coconut_match_check_7:  #643 (line in Coconut source)
                m = _coconut_match_set_name_m  #643 (line in Coconut source)
                func = _coconut_match_set_name_func  #643 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(m, _flat_items(m, func))  #643 (line in Coconut source)

        if not _coconut_match_check_7:  #644 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #644 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #644 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #644 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #644 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_71  #644 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_72  #644 (line in Coconut source)
                if not _coconut_match_kwargs:  #644 (line in Coconut source)
                    _coconut_match_check_7 = True  #644 (line in Coconut source)
            if _coconut_match_check_7:  #644 (line in Coconut source)
                m = _coconut_match_set_name_m  #644 (line in Coconut source)
                func = _coconut_match_set_name_func  #644 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Monad", m)  #644 (line in Coconut source)



        if _coconut_match_check_7 is False:  #621 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bind[A, B, R, F]:', _coconut_match_args, _coconut_match_kwargs)  #621 (line in Coconut source)




@_coconut_tco  #647 (line in Coconut source)
def bindFrom(func: T.Any, m: T.Any) -> T.Any:  #647 (line in Coconut source)
    """
    bindFrom :: Monad m => (a -> m b) -> m a -> m b
    bindFrom = (=<<)
    """  #651 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, func)  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindFrom)  #647 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #655 (line in Coconut source)

@_coconut_tco  #655 (line in Coconut source)
def seqM(m1: T.Any, m2: _coconut_typevar_M_0) -> _coconut_typevar_M_0:  #655 (line in Coconut source)
    """
    seqM :: Monad m => m a -> m b -> m b
    seqM = (>>)
    """  #659 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda _: m2))  #660 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqM)  #655 (line in Coconut source)


@_coconut_tco  #663 (line in Coconut source)
def join(mm: T.Any) -> T.Any:  #663 (line in Coconut source)
    """
    join :: Monad m => m (m a) -> m a
    -- join is overridden by the __join__ method, if there is one,
    --  and is otherwise bind(mm, id)
    """  #668 (line in Coconut source)
    if (defines)(mm, "__join__") and not (defines)(mm, "__bind__"):  #669 (line in Coconut source)
        return _coconut_tail_call_of(method(mm, "__join__"))()  #669 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mm, ident)  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #663 (line in Coconut source)


def kleisli(f: T.Any, g: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #672 (line in Coconut source)
    """
    kleisli :: Monad m => (a -> m b) -> (b -> m c) -> a -> m c
    kleisli = (>=>)
    """  #676 (line in Coconut source)
    return lambda *args, **kwargs: (bind)(f(*args, **kwargs), g)  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisli)  #672 (line in Coconut source)


@_coconut_tco  #680 (line in Coconut source)
def kleisliFrom(g: T.Any, f: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #680 (line in Coconut source)
    """
    kleisliFrom :: Monad m => (b -> m c) -> (a -> m b) -> a -> m c
    kleisliFrom = (<=<)
    """  #684 (line in Coconut source)
    return _coconut_tail_call_of(kleisli)(f, g)  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisliFrom)  #680 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #688 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #688 (line in Coconut source)

@_coconut_tco  #688 (line in Coconut source)
def liftM(func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_B_5], m: T.Any) -> T.Any:  #688 (line in Coconut source)
    """
    liftM :: Monad m => (a1 -> r) -> m a1 -> m r
    """  #691 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda x: pure(func(x))))  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM)  #688 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #695 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #695 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #695 (line in Coconut source)

@_coconut_tco  #695 (line in Coconut source)
def liftM2(func: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_B_6], _coconut_typevar_C_2], m1: T.Any, m2: T.Any) -> T.Any:  #695 (line in Coconut source)
    """
    liftM2 :: Monad m => (a1 -> a2 -> r) -> m a1 -> m a2 -> m r
    """  #698 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda x: (bind)(m2, (lambda y: pure(func(x, y))))))  #699 (line in Coconut source)


# Semigroup and Monoid:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM2)  #695 (line in Coconut source)


if TYPE_CHECKING:  #705 (line in Coconut source)
    @_coconut_tco  #705 (line in Coconut source)
    def _mappend(x: T.Any, y: T.Any) -> T.Any:  #705 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #705 (line in Coconut source)

        _coconut_case_x_2 = x  #708 (line in Coconut source)
        _coconut_case_y_0 = y  #708 (line in Coconut source)
        if (defines)(_coconut_case_x_2, "__mappend__"):  #708 (line in Coconut source)
            return method(_coconut_case_x_2, "__mappend__")(_coconut_case_y_0)  #708 (line in Coconut source)
        _coconut_case_instance_32 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #709 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_32):  #709 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #709 (line in Coconut source)
            return ByType("mappend", lambda example: mappend((asTypeOf)(_coconut_case_x_3, example), (asTypeOf)(y, example)))  #710 (line in Coconut source)
        if x is None:  #711 (line in Coconut source)
            return None  #711 (line in Coconut source)
        _coconut_case_item_25 = x  #712 (line in Coconut source)
        if _coconut.bool():  #712 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #712 (line in Coconut source)
            _coconut_case_y_1 = y  #712 (line in Coconut source)
            if len(_coconut_case_x_4) == len(_coconut_case_y_1):  #712 (line in Coconut source)
                return tuple((mappend(a, b) for a, b in zip(_coconut_case_x_4, _coconut_case_y_1)))  #712 (line in Coconut source)
        _coconut_case_item_26 = x  #713 (line in Coconut source)
        if _coconut.bool():  #713 (line in Coconut source)
            raise TypeError("mappend: tuples must have the same length")  #714 (line in Coconut source)
        _coconut_case_item_27 = x  #715 (line in Coconut source)
        if _coconut.bool():  #715 (line in Coconut source)
            raise TypeError(  #716 (line in Coconut source)
                "numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #717 (line in Coconut source)
        _coconut_case_item_28 = x  #719 (line in Coconut source)
        if _coconut.bool():  #719 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #719 (line in Coconut source)
            return _coconut_case_x_5 + y  #719 (line in Coconut source)
        _coconut_case_item_29 = x  #720 (line in Coconut source)
        if _coconut.bool():  #720 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #720 (line in Coconut source)
            return _coconut_case_x_6 | y  #720 (line in Coconut source)
        _coconut_case_instance_33 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #721 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_33):  #721 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #721 (line in Coconut source)
            return rebuild(_coconut_case_x_7, (flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: y.items(), lambda: _coconut_case_x_7.items()))))  #721 (line in Coconut source)
        _coconut_case_item_30 = x  #722 (line in Coconut source)
        if _coconut.bool():  #722 (line in Coconut source)
            f = _coconut_sentinel  #722 (line in Coconut source)
            g = y  #722 (line in Coconut source)
            return lambda *args, **kwargs: mappend(f(*args, **kwargs), g(*args, **kwargs))  #722 (line in Coconut source)
        _coconut_case_instance_34 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #723 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_34):  #723 (line in Coconut source)
            _coconut_case_x_8 = _coconut_sentinel  #723 (line in Coconut source)
            return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_case_x_8), _coconut_eager_thunk(lambda: y))))  #723 (line in Coconut source)
# (only a data type with any number of fields, data Xs(*xs), is a list of them)
        _coconut_case_item_31 = x  #725 (line in Coconut source)
        if _coconut.bool():  #726 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #725 (line in Coconut source)
            return (safe_call(  #726 (line in Coconut source)
                _coconut_implicit_lambda(lambda _=None:  #728 (line in Coconut source)
                rebuild(_coconut_case_x_9, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_case_x_9), _coconut_eager_thunk(lambda: y)))))))  #726 (line in Coconut source)
                .expect_error(TypeError)  #727 (line in Coconut source)
                .result_or_else(lambda _: noInstance("Semigroup", _coconut_case_x_9)))  #728 (line in Coconut source)
        _coconut_case_instance_35 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #730 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_35):  #730 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #730 (line in Coconut source)
            return rebuild(_coconut_case_x_10, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_case_x_10), _coconut_eager_thunk(lambda: y)))))  #730 (line in Coconut source)
        _coconut_case_x_11 = _coconut_sentinel  #731 (line in Coconut source)
        return noInstance("Semigroup", _coconut_case_x_11)  #731 (line in Coconut source)


else:  #705 (line in Coconut source)
    @_coconut_tco  #705 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #706 (line in Coconut source)
    def _mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #705 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #705 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #705 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #705 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #705 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #705 (line in Coconut source)
        if not _coconut_match_check_8:  #708 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #708 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #708 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #708 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #708 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_73  #708 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_74  #708 (line in Coconut source)
                if not _coconut_match_kwargs:  #708 (line in Coconut source)
                    _coconut_match_check_8 = True  #708 (line in Coconut source)
            if _coconut_match_check_8:  #708 (line in Coconut source)
                x = _coconut_match_set_name_x  #708 (line in Coconut source)
                y = _coconut_match_set_name_y  #708 (line in Coconut source)
                if (defines)(x, "__mappend__"):  #708 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__mappend__"))(y)  #708 (line in Coconut source)
                else:  #708 (line in Coconut source)
                    _coconut_match_check_8 = False  #708 (line in Coconut source)

        if not _coconut_match_check_8:  #709 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #709 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #709 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #709 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #709 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_75, Polymorphic):  #709 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_75  #709 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_76  #709 (line in Coconut source)
                    if not _coconut_match_kwargs:  #709 (line in Coconut source)
                        _coconut_match_check_8 = True  #709 (line in Coconut source)
            if _coconut_match_check_8:  #709 (line in Coconut source)
                x = _coconut_match_set_name_x  #709 (line in Coconut source)
                y = _coconut_match_set_name_y  #709 (line in Coconut source)

                return ByType("mappend", lambda example: mappend((asTypeOf)(x, example), (asTypeOf)(y, example)))  #710 (line in Coconut source)

        if not _coconut_match_check_8:  #711 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #711 (line in Coconut source)
            if _coconut_match_args_len == 2:  #711 (line in Coconut source)
                if _coconut_match_args[0] is None:  #711 (line in Coconut source)
                    if not _coconut_match_kwargs:  #711 (line in Coconut source)
                        _coconut_match_check_8 = True  #711 (line in Coconut source)
            if _coconut_match_check_8:  #711 (line in Coconut source)

                return None  #711 (line in Coconut source)

        if not _coconut_match_check_8:  #712 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #712 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #712 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #712 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #712 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_77):  #712 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_77  #712 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_78  #712 (line in Coconut source)
                    if not _coconut_match_kwargs:  #712 (line in Coconut source)
                        _coconut_match_check_8 = True  #712 (line in Coconut source)
            if _coconut_match_check_8:  #712 (line in Coconut source)
                x = _coconut_match_set_name_x  #712 (line in Coconut source)
                y = _coconut_match_set_name_y  #712 (line in Coconut source)
                if len(x) == len(y):  #712 (line in Coconut source)

                    return tuple((mappend(a, b) for a, b in zip(x, y)))  #712 (line in Coconut source)
                else:  #712 (line in Coconut source)
                    _coconut_match_check_8 = False  #712 (line in Coconut source)

        if not _coconut_match_check_8:  #713 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #713 (line in Coconut source)
            if _coconut_match_args_len == 2:  #713 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_args[0]):  #713 (line in Coconut source)
                    if not _coconut_match_kwargs:  #713 (line in Coconut source)
                        _coconut_match_check_8 = True  #713 (line in Coconut source)
            if _coconut_match_check_8:  #713 (line in Coconut source)

                raise TypeError("mappend: tuples must have the same length")  #714 (line in Coconut source)

        if not _coconut_match_check_8:  #715 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #715 (line in Coconut source)
            if _coconut_match_args_len == 2:  #715 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (bool, int, float, complex)):  #715 (line in Coconut source)
                    if not _coconut_match_kwargs:  #715 (line in Coconut source)
                        _coconut_match_check_8 = True  #715 (line in Coconut source)
            if _coconut_match_check_8:  #715 (line in Coconut source)

                raise TypeError(  #716 (line in Coconut source)
                    "numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #717 (line in Coconut source)

        if not _coconut_match_check_8:  #719 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #719 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #719 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #719 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #719 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_79, (str, bytes, list)):  #719 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_79  #719 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_80  #719 (line in Coconut source)
                    if not _coconut_match_kwargs:  #719 (line in Coconut source)
                        _coconut_match_check_8 = True  #719 (line in Coconut source)
            if _coconut_match_check_8:  #719 (line in Coconut source)
                x = _coconut_match_set_name_x  #719 (line in Coconut source)
                y = _coconut_match_set_name_y  #719 (line in Coconut source)

                return x + y  #719 (line in Coconut source)

        if not _coconut_match_check_8:  #720 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #720 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #720 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #720 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #720 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_81, (set, frozenset)):  #720 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_81  #720 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_82  #720 (line in Coconut source)
                    if not _coconut_match_kwargs:  #720 (line in Coconut source)
                        _coconut_match_check_8 = True  #720 (line in Coconut source)
            if _coconut_match_check_8:  #720 (line in Coconut source)
                x = _coconut_match_set_name_x  #720 (line in Coconut source)
                y = _coconut_match_set_name_y  #720 (line in Coconut source)

                return x | y  #720 (line in Coconut source)

        if not _coconut_match_check_8:  #721 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #721 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #721 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #721 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #721 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_83, _Mapping):  #721 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_83  #721 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_84  #721 (line in Coconut source)
                    if not _coconut_match_kwargs:  #721 (line in Coconut source)
                        _coconut_match_check_8 = True  #721 (line in Coconut source)
            if _coconut_match_check_8:  #721 (line in Coconut source)
                x = _coconut_match_set_name_x  #721 (line in Coconut source)
                y = _coconut_match_set_name_y  #721 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, (flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: y.items(), lambda: x.items()))))  #721 (line in Coconut source)

        if not _coconut_match_check_8:  #722 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #722 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #722 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #722 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #722 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_85):  #722 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_85  #722 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_86  #722 (line in Coconut source)
                    if not _coconut_match_kwargs:  #722 (line in Coconut source)
                        _coconut_match_check_8 = True  #722 (line in Coconut source)
            if _coconut_match_check_8:  #722 (line in Coconut source)
                f = _coconut_match_set_name_f  #722 (line in Coconut source)
                g = _coconut_match_set_name_g  #722 (line in Coconut source)

                return lambda *args, **kwargs: mappend(f(*args, **kwargs), g(*args, **kwargs))  #722 (line in Coconut source)

        if not _coconut_match_check_8:  #723 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #723 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #723 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #723 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #723 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_87, _Iterator):  #723 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_87  #723 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_88  #723 (line in Coconut source)
                    if not _coconut_match_kwargs:  #723 (line in Coconut source)
                        _coconut_match_check_8 = True  #723 (line in Coconut source)
            if _coconut_match_check_8:  #723 (line in Coconut source)
                x = _coconut_match_set_name_x  #723 (line in Coconut source)
                y = _coconut_match_set_name_y  #723 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #723 (line in Coconut source)


        if not _coconut_match_check_8:  #725 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #725 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #725 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #725 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #725 (line in Coconut source)
                if (_is_data)(_coconut_match_temp_89):  #725 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_89  #725 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_90  #725 (line in Coconut source)
                    if not _coconut_match_kwargs:  #725 (line in Coconut source)
                        _coconut_match_check_8 = True  #725 (line in Coconut source)
            if _coconut_match_check_8:  #725 (line in Coconut source)
                x = _coconut_match_set_name_x  #725 (line in Coconut source)
                y = _coconut_match_set_name_y  #725 (line in Coconut source)

                return _coconut_tail_call_of(safe_call(  #726 (line in Coconut source)
                    _coconut_implicit_lambda(lambda _=None:  #728 (line in Coconut source)
                    rebuild(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))))  #726 (line in Coconut source)
                    .expect_error(TypeError)  #727 (line in Coconut source)
                    .result_or_else)(lambda _: noInstance("Semigroup", x))  #728 (line in Coconut source)

        if not _coconut_match_check_8:  #730 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #730 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #730 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #730 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #730 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_91, _Iterable):  #730 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_91  #730 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_92  #730 (line in Coconut source)
                    if not _coconut_match_kwargs:  #730 (line in Coconut source)
                        _coconut_match_check_8 = True  #730 (line in Coconut source)
            if _coconut_match_check_8:  #730 (line in Coconut source)
                x = _coconut_match_set_name_x  #730 (line in Coconut source)
                y = _coconut_match_set_name_y  #730 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #730 (line in Coconut source)

        if not _coconut_match_check_8:  #731 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #731 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #731 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #731 (line in Coconut source)
                if not _coconut_match_kwargs:  #731 (line in Coconut source)
                    _coconut_match_check_8 = True  #731 (line in Coconut source)
            if _coconut_match_check_8:  #731 (line in Coconut source)
                x = _coconut_match_set_name_x  #731 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Semigroup", x)  #731 (line in Coconut source)



        if _coconut_match_check_8 is False:  #705 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mappend:', _coconut_match_args, _coconut_match_kwargs)  #705 (line in Coconut source)




if TYPE_CHECKING:  #734 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #734 (line in Coconut source)
    def mappend(x: _coconut_typevar_A_10, y: _coconut_typevar_A_10) -> _coconut_typevar_A_10:  #734 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #734 (line in Coconut source)

        if _coconut.isinstance(x, Mempty):  #744 (line in Coconut source)
            return y  #744 (line in Coconut source)
        if _coconut.isinstance(y, Mempty):  #745 (line in Coconut source)
            return x  #745 (line in Coconut source)
        return (lambda rx: _mappend(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #746 (line in Coconut source)


else:  #734 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #734 (line in Coconut source)
    def mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #734 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #734 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #734 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #734 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #734 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #734 (line in Coconut source)
        if not _coconut_match_check_9:  #744 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #744 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #744 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0]  #744 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #744 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_93, Mempty):  #744 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_data_fields(_coconut_match_temp_93, Mempty, 'Mempty', 0)  #744 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_94  #744 (line in Coconut source)
                    if _coconut_match_temp_95 is not None:  #744 (line in Coconut source)
                        if not _coconut_match_kwargs:  #744 (line in Coconut source)
                            _coconut_match_check_9 = True  #744 (line in Coconut source)
            if _coconut_match_check_9:  #744 (line in Coconut source)
                y = _coconut_match_set_name_y  #744 (line in Coconut source)

                return y  #744 (line in Coconut source)

        if not _coconut_match_check_9:  #745 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #745 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #745 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #745 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1]  #745 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_96, Mempty):  #745 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_data_fields(_coconut_match_temp_96, Mempty, 'Mempty', 0)  #745 (line in Coconut source)
                    if _coconut_match_temp_97 is not None:  #745 (line in Coconut source)
                        if not _coconut_match_kwargs:  #745 (line in Coconut source)
                            _coconut_match_check_9 = True  #745 (line in Coconut source)
            if _coconut_match_check_9:  #745 (line in Coconut source)
                x = _coconut_match_set_name_x  #745 (line in Coconut source)

                return x  #745 (line in Coconut source)

        if not _coconut_match_check_9:  #746 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #746 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #746 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #746 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #746 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_98  #746 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_99  #746 (line in Coconut source)
                if not _coconut_match_kwargs:  #746 (line in Coconut source)
                    _coconut_match_check_9 = True  #746 (line in Coconut source)
            if _coconut_match_check_9:  #746 (line in Coconut source)
                x = _coconut_match_set_name_x  #746 (line in Coconut source)
                y = _coconut_match_set_name_y  #746 (line in Coconut source)

                return (lambda rx: _mappend(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #746 (line in Coconut source)



        if _coconut_match_check_9 is False:  #734 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mappend[A]:', _coconut_match_args, _coconut_match_kwargs)  #734 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #749 (line in Coconut source)

def mconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #749 (line in Coconut source)
    """
    mconcat :: Monoid a => [a] -> a
    """  #752 (line in Coconut source)
    return (reduce)(lambda acc, x: mappend(x, acc), reversed(tuple(xs)), mempty)  #753 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #749 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #756 (line in Coconut source)

def sconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> _coconut_typevar_A_12:  #756 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #759 (line in Coconut source)
    return reduce(mappend, xs)  #760 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #756 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #763 (line in Coconut source)

@_coconut_tco  #763 (line in Coconut source)
def stimes(n: int, x: _coconut_typevar_A_13) -> _coconut_typevar_A_13:  #763 (line in Coconut source)
    """
    stimes :: (Integral b, Semigroup a) => b -> a -> a
    """  #766 (line in Coconut source)
    if n <= 0:  #767 (line in Coconut source)
        raise ValueError("stimes: positive multiplier expected")  #768 (line in Coconut source)
    return _coconut_tail_call_of((sconcat))((x,) * n)  #769 (line in Coconut source)


# Alternative and MonadPlus:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimes)  #763 (line in Coconut source)


if TYPE_CHECKING:  #775 (line in Coconut source)
    @_coconut_tco  #775 (line in Coconut source)
    def _alt(x: T.Any, y: T.Any) -> T.Any:  #775 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #775 (line in Coconut source)

        _coconut_case_x_12 = x  #778 (line in Coconut source)
        _coconut_case_y_2 = y  #778 (line in Coconut source)
        if (defines)(_coconut_case_x_12, "__alt__"):  #778 (line in Coconut source)
            return method(_coconut_case_x_12, "__alt__")(_coconut_case_y_2)  #778 (line in Coconut source)
        _coconut_case_item_32 = x  #779 (line in Coconut source)
        if _coconut.bool():  #779 (line in Coconut source)
            return y  #779 (line in Coconut source)
# a monad transformer that has no instance of its own uses the inner monad's
        _coconut_case_x_13 = _coconut_sentinel  #781 (line in Coconut source)
        _coconut_case_y_3 = y  #781 (line in Coconut source)
        if (defines)(_coconut_case_x_13, "__controlT__"):  #781 (line in Coconut source)
            return method(_coconut_case_x_13, "__controlT__")(lambda run: (alt)(run(_coconut_case_x_13), run(_coconut_case_y_3)))  #781 (line in Coconut source)
        _coconut_case_instance_36 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #782 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_36):  #782 (line in Coconut source)
            _coconut_case_x_14 = _coconut_sentinel  #782 (line in Coconut source)
            return ByType("<|>", lambda example: alt((asTypeOf)(_coconut_case_x_14, example), (asTypeOf)(y, example)))  #782 (line in Coconut source)
        _coconut_case_item_33 = x  #783 (line in Coconut source)
        if _coconut.bool():  #783 (line in Coconut source)
            _coconut_case_x_15 = _coconut_sentinel  #783 (line in Coconut source)
            return _coconut_case_x_15 + y  #783 (line in Coconut source)
        _coconut_case_instance_37 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #784 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_37):  #784 (line in Coconut source)
            _coconut_case_x_16 = _coconut_sentinel  #784 (line in Coconut source)
            return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_case_x_16), _coconut_eager_thunk(lambda: y))))  #784 (line in Coconut source)
        _coconut_case_instance_38 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #785 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_38):  #785 (line in Coconut source)
            _coconut_case_x_17 = _coconut_sentinel  #785 (line in Coconut source)
            return rebuild(_coconut_case_x_17, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_case_x_17), _coconut_eager_thunk(lambda: y)))))  #785 (line in Coconut source)
        _coconut_case_x_18 = _coconut_sentinel  #786 (line in Coconut source)
        return noInstance("Alternative", _coconut_case_x_18)  #786 (line in Coconut source)


else:  #775 (line in Coconut source)
    @_coconut_tco  #775 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #776 (line in Coconut source)
    def _alt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #775 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #775 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #775 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #775 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #775 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #775 (line in Coconut source)
        if not _coconut_match_check_10:  #778 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #778 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #778 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #778 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #778 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_100  #778 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_101  #778 (line in Coconut source)
                if not _coconut_match_kwargs:  #778 (line in Coconut source)
                    _coconut_match_check_10 = True  #778 (line in Coconut source)
            if _coconut_match_check_10:  #778 (line in Coconut source)
                x = _coconut_match_set_name_x  #778 (line in Coconut source)
                y = _coconut_match_set_name_y  #778 (line in Coconut source)
                if (defines)(x, "__alt__"):  #778 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__alt__"))(y)  #778 (line in Coconut source)
                else:  #778 (line in Coconut source)
                    _coconut_match_check_10 = False  #778 (line in Coconut source)

        if not _coconut_match_check_10:  #779 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #779 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #779 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (Fail, Empty)):  #779 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #779 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_102  #779 (line in Coconut source)
                    if not _coconut_match_kwargs:  #779 (line in Coconut source)
                        _coconut_match_check_10 = True  #779 (line in Coconut source)
            if _coconut_match_check_10:  #779 (line in Coconut source)
                y = _coconut_match_set_name_y  #779 (line in Coconut source)

                return y  #779 (line in Coconut source)


        if not _coconut_match_check_10:  #781 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #781 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #781 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #781 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #781 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_103  #781 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_104  #781 (line in Coconut source)
                if not _coconut_match_kwargs:  #781 (line in Coconut source)
                    _coconut_match_check_10 = True  #781 (line in Coconut source)
            if _coconut_match_check_10:  #781 (line in Coconut source)
                x = _coconut_match_set_name_x  #781 (line in Coconut source)
                y = _coconut_match_set_name_y  #781 (line in Coconut source)
                if (defines)(x, "__controlT__"):  #781 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__controlT__"))(lambda run: (alt)(run(x), run(y)))  #781 (line in Coconut source)
                else:  #781 (line in Coconut source)
                    _coconut_match_check_10 = False  #781 (line in Coconut source)

        if not _coconut_match_check_10:  #782 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #782 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #782 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #782 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #782 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_105, Polymorphic):  #782 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_105  #782 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_106  #782 (line in Coconut source)
                    if not _coconut_match_kwargs:  #782 (line in Coconut source)
                        _coconut_match_check_10 = True  #782 (line in Coconut source)
            if _coconut_match_check_10:  #782 (line in Coconut source)
                x = _coconut_match_set_name_x  #782 (line in Coconut source)
                y = _coconut_match_set_name_y  #782 (line in Coconut source)

                return ByType("<|>", lambda example: alt((asTypeOf)(x, example), (asTypeOf)(y, example)))  #782 (line in Coconut source)

        if not _coconut_match_check_10:  #783 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #783 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #783 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #783 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #783 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_107, (str, bytes, list, tuple)):  #783 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_107  #783 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_108  #783 (line in Coconut source)
                    if not _coconut_match_kwargs:  #783 (line in Coconut source)
                        _coconut_match_check_10 = True  #783 (line in Coconut source)
            if _coconut_match_check_10:  #783 (line in Coconut source)
                x = _coconut_match_set_name_x  #783 (line in Coconut source)
                y = _coconut_match_set_name_y  #783 (line in Coconut source)

                return x + y  #783 (line in Coconut source)

        if not _coconut_match_check_10:  #784 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #784 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #784 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #784 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #784 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_109, _Iterator):  #784 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_109  #784 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_110  #784 (line in Coconut source)
                    if not _coconut_match_kwargs:  #784 (line in Coconut source)
                        _coconut_match_check_10 = True  #784 (line in Coconut source)
            if _coconut_match_check_10:  #784 (line in Coconut source)
                x = _coconut_match_set_name_x  #784 (line in Coconut source)
                y = _coconut_match_set_name_y  #784 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #784 (line in Coconut source)

        if not _coconut_match_check_10:  #785 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #785 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #785 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #785 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #785 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_111, _Iterable):  #785 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_111  #785 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_112  #785 (line in Coconut source)
                    if not _coconut_match_kwargs:  #785 (line in Coconut source)
                        _coconut_match_check_10 = True  #785 (line in Coconut source)
            if _coconut_match_check_10:  #785 (line in Coconut source)
                x = _coconut_match_set_name_x  #785 (line in Coconut source)
                y = _coconut_match_set_name_y  #785 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #785 (line in Coconut source)

        if not _coconut_match_check_10:  #786 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #786 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #786 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #786 (line in Coconut source)
                if not _coconut_match_kwargs:  #786 (line in Coconut source)
                    _coconut_match_check_10 = True  #786 (line in Coconut source)
            if _coconut_match_check_10:  #786 (line in Coconut source)
                x = _coconut_match_set_name_x  #786 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Alternative", x)  #786 (line in Coconut source)



        if _coconut_match_check_10 is False:  #775 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alt:', _coconut_match_args, _coconut_match_kwargs)  #775 (line in Coconut source)




if TYPE_CHECKING:  #789 (line in Coconut source)
    @_coconut_tco  #789 (line in Coconut source)
    def alt(x: T.Any, y: T.Any) -> T.Any:  #789 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #789 (line in Coconut source)

        if _coconut.isinstance(x, Empty):  #797 (line in Coconut source)
            return y  #797 (line in Coconut source)
        if _coconut.isinstance(y, Empty):  #798 (line in Coconut source)
            return x  #798 (line in Coconut source)
        _coconut_case_item_34 = x  #799 (line in Coconut source)
        _coconut_case_instance_39 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #799 (line in Coconut source)
        if _coconut.bool():  #799 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_34, _coconut_case_instance_39)  #799 (line in Coconut source)
            _coconut_case_x_19 = _coconut_case_item_34  #799 (line in Coconut source)
            _coconut_case_y_4 = y  #799 (line in Coconut source)
            if (defines)(_coconut_case_x_19, "__alt__"):  #799 (line in Coconut source)
                return method(_coconut_case_x_19, "__alt__")(_coconut_case_y_4)  #799 (line in Coconut source)
        _coconut_case_instance_40 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #800 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_40):  #800 (line in Coconut source)
            _coconut_case_x_20 = _coconut_sentinel  #800 (line in Coconut source)
            return (alt)(_coconut_case_x_20.generalize(), y)  #800 (line in Coconut source)
        _coconut_case_item_35 = x  #801 (line in Coconut source)
        _coconut_case_instance_41 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #801 (line in Coconut source)
        _coconut_case_item_36 = y  #801 (line in Coconut source)
        _coconut_case_instance_42 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #801 (line in Coconut source)
        if _coconut.bool():  #803 (line in Coconut source)
            _coconut_case_x_21 = _coconut_sentinel  #801 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_35, _coconut_case_instance_41)  #803 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_36, _coconut_case_instance_42)  #803 (line in Coconut source)
            _coconut_case_y_5 = _coconut_case_item_36  #803 (line in Coconut source)
            if not ((defines)(_coconut_case_y_5, "__alt__") and (isinstance)(_coconut_case_x_21, (Pure, Fail))):  #803 (line in Coconut source)
                return (alt)(_coconut_case_x_21, _coconut_case_y_5.generalize())  #804 (line in Coconut source)
        _coconut_case_x_22 = _coconut_sentinel  #805 (line in Coconut source)
        return (lambda rx: _alt(rx, (asTypeOf)(y, rx)))(((asTypeOf)(_coconut_case_x_22, y)))  #805 (line in Coconut source)


else:  #789 (line in Coconut source)
    @_coconut_tco  #789 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #795 (line in Coconut source)
    def alt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #789 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #789 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #789 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #789 (line in Coconut source)
        while True:  #789 (line in Coconut source)

            _coconut_match_check_11 = False  # type: _coconut.bool  #789 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #789 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #789 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #789 (line in Coconut source)
            if not _coconut_match_check_11:  #797 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #797 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #797 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[0]  #797 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #797 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_113, Empty):  #797 (line in Coconut source)
                        _coconut_match_temp_115 = _coconut_match_data_fields(_coconut_match_temp_113, Empty, 'Empty', 0)  #797 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_114  #797 (line in Coconut source)
                        if _coconut_match_temp_115 is not None:  #797 (line in Coconut source)
                            if not _coconut_match_kwargs:  #797 (line in Coconut source)
                                _coconut_match_check_11 = True  #797 (line in Coconut source)
                if _coconut_match_check_11:  #797 (line in Coconut source)
                    y = _coconut_match_set_name_y  #797 (line in Coconut source)

                    return y  #797 (line in Coconut source)

            if not _coconut_match_check_11:  #798 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #798 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #798 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #798 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_args[1]  #798 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_116, Empty):  #798 (line in Coconut source)
                        _coconut_match_temp_117 = _coconut_match_data_fields(_coconut_match_temp_116, Empty, 'Empty', 0)  #798 (line in Coconut source)
                        if _coconut_match_temp_117 is not None:  #798 (line in Coconut source)
                            if not _coconut_match_kwargs:  #798 (line in Coconut source)
                                _coconut_match_check_11 = True  #798 (line in Coconut source)
                if _coconut_match_check_11:  #798 (line in Coconut source)
                    x = _coconut_match_set_name_x  #798 (line in Coconut source)

                    return x  #798 (line in Coconut source)

            if not _coconut_match_check_11:  #799 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #799 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #799 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #799 (line in Coconut source)
                    _coconut_match_temp_119 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #799 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_118, Generalizable):  #799 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_118  #799 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_119  #799 (line in Coconut source)
                        if not _coconut_match_kwargs:  #799 (line in Coconut source)
                            _coconut_match_check_11 = True  #799 (line in Coconut source)
                if _coconut_match_check_11:  #799 (line in Coconut source)
                    x = _coconut_match_set_name_x  #799 (line in Coconut source)
                    y = _coconut_match_set_name_y  #799 (line in Coconut source)
                    if (defines)(x, "__alt__"):  #799 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__alt__"))(y)  #799 (line in Coconut source)
                    else:  #799 (line in Coconut source)
                        _coconut_match_check_11 = False  #799 (line in Coconut source)

            if not _coconut_match_check_11:  #800 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #800 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #800 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #800 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #800 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_120, Generalizable):  #800 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_120  #800 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_121  #800 (line in Coconut source)
                        if not _coconut_match_kwargs:  #800 (line in Coconut source)
                            _coconut_match_check_11 = True  #800 (line in Coconut source)
                if _coconut_match_check_11:  #800 (line in Coconut source)
                    x = _coconut_match_set_name_x  #800 (line in Coconut source)
                    y = _coconut_match_set_name_y  #800 (line in Coconut source)

                    try:  #800 (line in Coconut source)
                        _coconut_tre_check_0 = alt is _coconut_recursive_func_1  #800 (line in Coconut source)
                    except _coconut.NameError:  #800 (line in Coconut source)
                        _coconut_tre_check_0 = False  #800 (line in Coconut source)
                    if _coconut_tre_check_0:  #800 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.generalize(), y)  #800 (line in Coconut source)
                        continue  #800 (line in Coconut source)
                    else:  #800 (line in Coconut source)
                        return _coconut_tail_call_of(alt)(x.generalize(), y)  #800 (line in Coconut source)


            if not _coconut_match_check_11:  #801 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #801 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #801 (line in Coconut source)
                    _coconut_match_temp_122 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #801 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #801 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_122, Polymorphic):  #801 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_122  #801 (line in Coconut source)
                        if (isinstance)(_coconut_match_temp_123, Generalizable):  #801 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_123  #801 (line in Coconut source)
                            if not _coconut_match_kwargs:  #801 (line in Coconut source)
                                _coconut_match_check_11 = True  #801 (line in Coconut source)
                if _coconut_match_check_11:  #801 (line in Coconut source)
                    x = _coconut_match_set_name_x  #801 (line in Coconut source)
                    y = _coconut_match_set_name_y  #801 (line in Coconut source)
                    if not ((defines)(y, "__alt__") and (isinstance)(x, (Pure, Fail))):  #803 (line in Coconut source)

                        try:  #804 (line in Coconut source)
                            _coconut_tre_check_0 = alt is _coconut_recursive_func_1  #804 (line in Coconut source)
                        except _coconut.NameError:  #804 (line in Coconut source)
                            _coconut_tre_check_0 = False  #804 (line in Coconut source)
                        if _coconut_tre_check_0:  #804 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x,  #801 (line in Coconut source)
                                y.generalize())  #804 (line in Coconut source)
                            continue  #801 (line in Coconut source)
                        else:  #804 (line in Coconut source)
                            return _coconut_tail_call_of(alt)(x, y.generalize())  #804 (line in Coconut source)

                    else:  #803 (line in Coconut source)
                        _coconut_match_check_11 = False  #801 (line in Coconut source)

            if not _coconut_match_check_11:  #805 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #805 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #805 (line in Coconut source)
                    _coconut_match_temp_124 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #805 (line in Coconut source)
                    _coconut_match_temp_125 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #805 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_124  #805 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_125  #805 (line in Coconut source)
                    if not _coconut_match_kwargs:  #805 (line in Coconut source)
                        _coconut_match_check_11 = True  #805 (line in Coconut source)
                if _coconut_match_check_11:  #805 (line in Coconut source)
                    x = _coconut_match_set_name_x  #805 (line in Coconut source)
                    y = _coconut_match_set_name_y  #805 (line in Coconut source)

                    return (lambda rx: _alt(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #805 (line in Coconut source)



            if _coconut_match_check_11 is False:  #789 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def alt:', _coconut_match_args, _coconut_match_kwargs)  #789 (line in Coconut source)
            return None  #789 (line in Coconut source)

    _coconut_recursive_func_1 = alt  #789 (line in Coconut source)



mplus = alt  #808 (line in Coconut source)

#: mzero :: MonadPlus m => m a
mzero: T.Any = empty  #811 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #811 (line in Coconut source)


@_coconut_tco  #814 (line in Coconut source)
def guard(cond: bool) -> T.Any:  #814 (line in Coconut source)
    """
    guard :: Alternative f => Bool -> f ()
    """  #817 (line in Coconut source)
    if cond:  #818 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #818 (line in Coconut source)
    return empty  #818 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guard)  #814 (line in Coconut source)


@_coconut_tco  #821 (line in Coconut source)
def optional(xs: T.Any) -> T.Any:  #821 (line in Coconut source)
    """
    import Control.Applicative
    optional :: Alternative f => f a -> f (Maybe a)
    """  #825 (line in Coconut source)
    from prelude.base.types import Just  #826 (line in Coconut source)
    from prelude.base.types import nothing  #826 (line in Coconut source)
    return _coconut_tail_call_of((alt))(fmap(Just, xs), pure(nothing))  #827 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #821 (line in Coconut source)


if TYPE_CHECKING:  #830 (line in Coconut source)
    @_coconut_tco  #830 (line in Coconut source)
    def onwards(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #830 (line in Coconut source)
        """bind, without going a level deeper if there's no action to run."""  #830 (line in Coconut source)

        if _coconut.isinstance(m, Pure):  #833 (line in Coconut source)
            x = m.val  #833 (line in Coconut source)
            return func(x)  #833 (line in Coconut source)
        return (bind)(m, func)  #834 (line in Coconut source)


else:  #830 (line in Coconut source)
    @_coconut_tco  #830 (line in Coconut source)
    @_coconut_match_params('0 m, func', {"m": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #831 (line in Coconut source)
    def onwards(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #830 (line in Coconut source)
        """bind, without going a level deeper if there's no action to run."""  #830 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #830 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #830 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #830 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #830 (line in Coconut source)
        if not _coconut_match_check_12:  #833 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #833 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #833 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[0]  #833 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #833 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_126, Pure):  #833 (line in Coconut source)
                    _coconut_match_temp_128 = _coconut_match_data_fields(_coconut_match_temp_126, Pure, 'Pure', 1)  #833 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_127  #833 (line in Coconut source)
                    if _coconut_match_temp_128 is not None:  #833 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_128[0]  #833 (line in Coconut source)
                        if not _coconut_match_kwargs:  #833 (line in Coconut source)
                            _coconut_match_check_12 = True  #833 (line in Coconut source)
            if _coconut_match_check_12:  #833 (line in Coconut source)
                x = _coconut_match_set_name_x  #833 (line in Coconut source)
                func = _coconut_match_set_name_func  #833 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #833 (line in Coconut source)

        if not _coconut_match_check_12:  #834 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #834 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #834 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #834 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #834 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_129  #834 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_130  #834 (line in Coconut source)
                if not _coconut_match_kwargs:  #834 (line in Coconut source)
                    _coconut_match_check_12 = True  #834 (line in Coconut source)
            if _coconut_match_check_12:  #834 (line in Coconut source)
                m = _coconut_match_set_name_m  #834 (line in Coconut source)
                func = _coconut_match_set_name_func  #834 (line in Coconut source)

                return _coconut_tail_call_of((bind))(m, func)  #834 (line in Coconut source)



        if _coconut_match_check_12 is False:  #830 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def onwards:', _coconut_match_args, _coconut_match_kwargs)  #830 (line in Coconut source)




__all__ = [  #837 (line in Coconut source)
    "onwards",  #838 (line in Coconut source)
    "bot",  #839 (line in Coconut source)
    "Monadic",  #840 (line in Coconut source)
    "Polymorphic",  #841 (line in Coconut source)
    "Pure",  #842 (line in Coconut source)
    "Fail",  #843 (line in Coconut source)
    "Mempty",  #844 (line in Coconut source)
    "Empty",  #845 (line in Coconut source)
    "Deferred",  #846 (line in Coconut source)
    "DeferredBind",  #847 (line in Coconut source)
    "Lift",  #848 (line in Coconut source)
    "LiftIO",  #849 (line in Coconut source)
    "lift",  #850 (line in Coconut source)
    "liftIO",  #851 (line in Coconut source)
    "rebuild",  #852 (line in Coconut source)
    "pure_as",  #853 (line in Coconut source)
    "fail_as",  #854 (line in Coconut source)
    "mempty_as",  #855 (line in Coconut source)
    "empty_as",  #856 (line in Coconut source)
    "mempty",  #857 (line in Coconut source)
    "empty",  #858 (line in Coconut source)
    "pure",  #859 (line in Coconut source)
    "return_",  #860 (line in Coconut source)
    "fail",  #861 (line in Coconut source)
    "asTypeOf",  #862 (line in Coconut source)
    "asActionOf",  #863 (line in Coconut source)
    "SupportsFmap",  #864 (line in Coconut source)
    "fmap",  #865 (line in Coconut source)
    "fmapConst",  #866 (line in Coconut source)
    "fmapFlipped",  #867 (line in Coconut source)
    "fmapConstFlipped",  #868 (line in Coconut source)
    "void",  #869 (line in Coconut source)
    "ap",  #870 (line in Coconut source)
    "liftA",  #871 (line in Coconut source)
    "liftA2",  #872 (line in Coconut source)
    "liftA3",  #873 (line in Coconut source)
    "seqAr",  #874 (line in Coconut source)
    "seqAl",  #875 (line in Coconut source)
    "apFlipped",  #876 (line in Coconut source)
    "SupportsBind",  #877 (line in Coconut source)
    "bind",  #878 (line in Coconut source)
    "bindFrom",  #879 (line in Coconut source)
    "seqM",  #880 (line in Coconut source)
    "join",  #881 (line in Coconut source)
    "kleisli",  #882 (line in Coconut source)
    "kleisliFrom",  #883 (line in Coconut source)
    "liftM",  #884 (line in Coconut source)
    "liftM2",  #885 (line in Coconut source)
    "mappend",  #886 (line in Coconut source)
    "mconcat",  #887 (line in Coconut source)
    "sconcat",  #888 (line in Coconut source)
    "stimes",  #889 (line in Coconut source)
    "alt",  #890 (line in Coconut source)
    "mplus",  #891 (line in Coconut source)
    "mzero",  #892 (line in Coconut source)
    "guard",  #893 (line in Coconut source)
    "optional"]  #894 (line in Coconut source)
