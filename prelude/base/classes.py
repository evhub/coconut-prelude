#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x80951660

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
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
if TYPE_CHECKING:
    from __coconut__ import MYPY, _coconut_after_mypy
    if MYPY:
        from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
        _coconut_after_mypy()
    else:
        from __coconut__ import *  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #34 (line in Coconut source)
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
            return (  #127 (line in Coconut source)
                "".join(chars)  #128 (line in Coconut source)
                if all(((isinstance)(c, str) and len(c) == 1 for c in chars))  #129 (line in Coconut source)
                else list(chars))  #130 (line in Coconut source)
        _coconut_case_example_1 = _coconut_sentinel  #132 (line in Coconut source)
        if _is_subtype(_coconut_case_example_1, (bytes, bytearray)):  #132 (line in Coconut source)
            byte_values = tuple(items)  #133 (line in Coconut source)
            return (  #134 (line in Coconut source)
                list(byte_values)  #135 (line in Coconut source)
                if not all(((isinstance)(b, int) and 0 <= b < 256 for b in byte_values))  #136 (line in Coconut source)
                else bytearray(byte_values) if _is_subtype(_coconut_case_example_1, bytearray)  #137 (line in Coconut source)
                else bytes(byte_values))  #138 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #140 (line in Coconut source)
        if _is_subtype(_coconut_case_example_2, (range, _MappingView)):  #140 (line in Coconut source)
            return list(items)  #140 (line in Coconut source)
        _coconut_case_example_3 = _coconut_sentinel  # type: ignore  #141 (line in Coconut source)
        if _is_subtype(_coconut_case_example_3, _Mapping):  # type: ignore  #141 (line in Coconut source)
            return _type_of(_coconut_case_example_3)(items)  # type: ignore  #141 (line in Coconut source)
        _coconut_case_example_4 = _coconut_sentinel  #142 (line in Coconut source)
        if _is_subtype(_coconut_case_example_4, _Iterator) or not _is_subtype(_coconut_case_example_4, _Iterable):  #144 (line in Coconut source)
            return iter(tuple(items))  #145 (line in Coconut source)
        _coconut_case_example_5 = _coconut_sentinel  #146 (line in Coconut source)
        return makedata(_type_of(_coconut_case_example_5), *items, fallback_to_init=True)  #146 (line in Coconut source)


else:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    @_coconut_match_params('0 example, items', {"example": 'T.Any', "items": '_coconut.typing.Iterable[T.Any]', "return": 'T.Any'})  #121 (line in Coconut source)
    def rebuild(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
        """Build a container like example (an instance or a type) holding items."""  #121 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #121 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #121 (line in Coconut source)
        # a String, or a [Char] if the items aren't all Chars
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
                    return ("".join(chars)  #128 (line in Coconut source)
                        if all(((isinstance)(c, str) and len(c) == 1 for c in chars))  #129 (line in Coconut source)
                        else list(chars))  #130 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut_match_check_0 = False  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #132 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #132 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_2  #132 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_3  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)
                example = _coconut_match_set_name_example  #132 (line in Coconut source)
                items = _coconut_match_set_name_items  #132 (line in Coconut source)
                if _is_subtype(example, (bytes, bytearray)):  #132 (line in Coconut source)

                    byte_values = tuple(items)  #133 (line in Coconut source)
                    if not all(((isinstance)(b, int) and 0 <= b < 256 for b in byte_values)):  #136 (line in Coconut source)
                        return list(byte_values)  #135 (line in Coconut source)
                    if _is_subtype(example, bytearray):  #137 (line in Coconut source)
                        return _coconut_tail_call_of(bytearray)(byte_values)  #137 (line in Coconut source)
                    return bytes(byte_values)  #138 (line in Coconut source)
                else:  #132 (line in Coconut source)
                    _coconut_match_check_0 = False  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #140 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #140 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  #140 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_5  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_0 = True  #140 (line in Coconut source)
            if _coconut_match_check_0:  #140 (line in Coconut source)
                example = _coconut_match_set_name_example  #140 (line in Coconut source)
                items = _coconut_match_set_name_items  #140 (line in Coconut source)
                if _is_subtype(example, (range, _MappingView)):  #140 (line in Coconut source)

                    return list(items)  #140 (line in Coconut source)
                else:  #140 (line in Coconut source)
                    _coconut_match_check_0 = False  #140 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #141 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  # type: ignore  #141 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  # type: ignore  #141 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  # type: ignore  #141 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_6  # type: ignore  #141 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_7  # type: ignore  #141 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #141 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #141 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #141 (line in Coconut source)
                example = _coconut_match_set_name_example  # type: ignore  #141 (line in Coconut source)
                items = _coconut_match_set_name_items  # type: ignore  #141 (line in Coconut source)
                if _is_subtype(example, _Mapping):  # type: ignore  #141 (line in Coconut source)

                    return _coconut_tail_call_of(_type_of(example))(items)  # type: ignore  #141 (line in Coconut source)
                else:  # type: ignore  #141 (line in Coconut source)
                    _coconut_match_check_0 = False  # type: ignore  #141 (line in Coconut source)

        if not _coconut_match_check_0:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #142 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #142 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_8  #142 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_9  #142 (line in Coconut source)
                if not _coconut_match_kwargs:  #142 (line in Coconut source)
                    _coconut_match_check_0 = True  #142 (line in Coconut source)
            if _coconut_match_check_0:  #142 (line in Coconut source)
                example = _coconut_match_set_name_example  #142 (line in Coconut source)
                items = _coconut_match_set_name_items  #142 (line in Coconut source)
                if _is_subtype(example, _Iterator) or not _is_subtype(example, _Iterable):  #144 (line in Coconut source)

                    return iter(tuple(items))  #145 (line in Coconut source)
                else:  #144 (line in Coconut source)
                    _coconut_match_check_0 = False  #142 (line in Coconut source)

        if not _coconut_match_check_0:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #146 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #146 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #146 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_10  #146 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_11  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_match_check_0:  #146 (line in Coconut source)
                example = _coconut_match_set_name_example  #146 (line in Coconut source)
                items = _coconut_match_set_name_items  #146 (line in Coconut source)

                return makedata(_type_of(example), *items, fallback_to_init=True)  #146 (line in Coconut source)



        if _coconut_match_check_0 is False:  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rebuild', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)




@_coconut_tco  #149 (line in Coconut source)
def is_expected(x: T.Any) -> bool:  #149 (line in Coconut source)
    """
    Whether x is a Coconut Expected. Each separately compiled Coconut package
    has its own Expected class, so this recognizes any of them by interface.
    """  #153 (line in Coconut source)
    if TYPE_CHECKING:  #154 (line in Coconut source)
        return (isinstance)(x, Expected) or (  #154 (line in Coconut source)
            type(x).__name__ == "Expected"  #155 (line in Coconut source)
            and (hasattr)(x, "and_then") and  #156 (line in Coconut source)
            (hasattr)(x, "result_or_else"))  #157 (line in Coconut source)
    else:  #154 (line in Coconut source)
        _coconut_tail_operand_1 = (isinstance)(x, Expected)  #154 (line in Coconut source)
        if _coconut_tail_operand_1:  #155 (line in Coconut source)
            return _coconut_tail_operand_1  #155 (line in Coconut source)
        _coconut_tail_operand_1 = type(x).__name__ == "Expected"  #155 (line in Coconut source)
        if not _coconut_tail_operand_1:  #156 (line in Coconut source)
            return _coconut_tail_operand_1  #156 (line in Coconut source)
        _coconut_tail_operand_1 = (hasattr)(x, "and_then")  #156 (line in Coconut source)
        if not _coconut_tail_operand_1:  #157 (line in Coconut source)
            return _coconut_tail_operand_1  #157 (line in Coconut source)
        return _coconut_tail_call_of((hasattr))(x, "result_or_else")  #157 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_expected)  #149 (line in Coconut source)


def _function_value(example: T.Any) -> bool:  #161 (line in Coconut source)
    """Whether example is a function (rather than a type), for the function instances."""  #162 (line in Coconut source)
    return _is_function(example) and not (isinstance)(example, type)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_value)  #161 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _iterable_like(example: T.Any) -> bool:  #166 (line in Coconut source)
    """Whether example is an iterable or an iterable type, for the list instances."""  #167 (line in Coconut source)
    if TYPE_CHECKING:  #168 (line in Coconut source)
        return (isinstance)(example, _Iterable) or _is_subtype(example, _Iterable)  #168 (line in Coconut source)
    else:  #168 (line in Coconut source)
        _coconut_tail_operand_2 = (isinstance)(example, _Iterable)  #168 (line in Coconut source)
        if _coconut_tail_operand_2:  #168 (line in Coconut source)
            return _coconut_tail_operand_2  #168 (line in Coconut source)
        return _coconut_tail_call_of(_is_subtype)(example, _Iterable)  #168 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iterable_like)  #166 (line in Coconut source)


if TYPE_CHECKING:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def pure_as(x: T.Any, example: T.Any) -> T.Any:  #171 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #171 (line in Coconut source)

        _coconut_case_x_0 = x  #174 (line in Coconut source)
        _coconut_case_example_6 = example  #174 (line in Coconut source)
        if (defines)(_coconut_case_example_6, "__pure__"):  #174 (line in Coconut source)
            return method(_coconut_case_example_6, "__pure__")(_coconut_case_x_0)  #174 (line in Coconut source)
        _coconut_case_item_0 = example  #175 (line in Coconut source)
        if _coconut.bool():  #175 (line in Coconut source)
            _coconut_case_example_7 = _coconut_sentinel  #175 (line in Coconut source)
            return type(_coconut_case_example_7)(x)  #175 (line in Coconut source)
        _coconut_case_example_8 = _coconut_sentinel  #176 (line in Coconut source)
        _coconut_case_x_1 = x  #176 (line in Coconut source)
        if _coconut_case_example_8 is Expected:  #176 (line in Coconut source)
            return Expected(_coconut_case_x_1)  #176 (line in Coconut source)
        _coconut_case_item_1 = example  #177 (line in Coconut source)
        if _coconut.bool():  #177 (line in Coconut source)
            _coconut_case_example_9 = _coconut_sentinel  #177 (line in Coconut source)
            return const(x)  #177 (line in Coconut source)
        _coconut_case_item_2 = example  #178 (line in Coconut source)
        if _coconut.bool():  #178 (line in Coconut source)
            _coconut_case_example_10 = _coconut_sentinel  #178 (line in Coconut source)
            return rebuild(_coconut_case_example_10, (x,))  #178 (line in Coconut source)
        _coconut_case_example_11 = _coconut_sentinel  #179 (line in Coconut source)
        return noInstance("Applicative", _coconut_case_example_11)  #179 (line in Coconut source)


else:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    @_coconut_match_params('0 x, example', {"x": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #171 (line in Coconut source)
    def pure_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #171 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #171 (line in Coconut source)
        if not _coconut_match_check_1:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #174 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #174 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #174 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_13  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                    _coconut_match_check_1 = True  #174 (line in Coconut source)
            if _coconut_match_check_1:  #174 (line in Coconut source)
                x = _coconut_match_set_name_x  #174 (line in Coconut source)
                example = _coconut_match_set_name_example  #174 (line in Coconut source)
                if (defines)(example, "__pure__"):  #174 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__pure__"))(x)  #174 (line in Coconut source)
                else:  #174 (line in Coconut source)
                    _coconut_match_check_1 = False  #174 (line in Coconut source)

        if not _coconut_match_check_1:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #175 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #175 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #175 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #175 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_15):  #175 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_15  #175 (line in Coconut source)
                    if not _coconut_match_kwargs:  #175 (line in Coconut source)
                        _coconut_match_check_1 = True  #175 (line in Coconut source)
            if _coconut_match_check_1:  #175 (line in Coconut source)
                x = _coconut_match_set_name_x  #175 (line in Coconut source)
                example = _coconut_match_set_name_example  #175 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(x)  #175 (line in Coconut source)

        if not _coconut_match_check_1:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #176 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #176 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #176 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #176 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_17  #176 (line in Coconut source)
                if not _coconut_match_kwargs:  #176 (line in Coconut source)
                    _coconut_match_check_1 = True  #176 (line in Coconut source)
            if _coconut_match_check_1:  #176 (line in Coconut source)
                x = _coconut_match_set_name_x  #176 (line in Coconut source)
                example = _coconut_match_set_name_example  #176 (line in Coconut source)
                if example is Expected:  #176 (line in Coconut source)

                    return _coconut_tail_call_of(Expected)(x)  #176 (line in Coconut source)
                else:  #176 (line in Coconut source)
                    _coconut_match_check_1 = False  #176 (line in Coconut source)

        if not _coconut_match_check_1:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #177 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #177 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #177 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_18  #177 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_19):  #177 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_19  #177 (line in Coconut source)
                    if not _coconut_match_kwargs:  #177 (line in Coconut source)
                        _coconut_match_check_1 = True  #177 (line in Coconut source)
            if _coconut_match_check_1:  #177 (line in Coconut source)
                x = _coconut_match_set_name_x  #177 (line in Coconut source)
                example = _coconut_match_set_name_example  #177 (line in Coconut source)

                return const(x)  #177 (line in Coconut source)

        if not _coconut_match_check_1:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #178 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #178 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #178 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_20  #178 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_21):  #178 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_21  #178 (line in Coconut source)
                    if not _coconut_match_kwargs:  #178 (line in Coconut source)
                        _coconut_match_check_1 = True  #178 (line in Coconut source)
            if _coconut_match_check_1:  #178 (line in Coconut source)
                x = _coconut_match_set_name_x  #178 (line in Coconut source)
                example = _coconut_match_set_name_example  #178 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, (x,))  #178 (line in Coconut source)

        if not _coconut_match_check_1:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #179 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_22  #179 (line in Coconut source)
                if not _coconut_match_kwargs:  #179 (line in Coconut source)
                    _coconut_match_check_1 = True  #179 (line in Coconut source)
            if _coconut_match_check_1:  #179 (line in Coconut source)
                example = _coconut_match_set_name_example  #179 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Applicative", example)  #179 (line in Coconut source)



        if _coconut_match_check_1 is False:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pure_as', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)




if TYPE_CHECKING:  #182 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    def fail_as(msg: str, example: T.Any) -> T.Any:  #182 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #182 (line in Coconut source)

        _coconut_case_example_12 = example  #185 (line in Coconut source)
        if (defines)(_coconut_case_example_12, "__fail__"):  #185 (line in Coconut source)
            return method(_coconut_case_example_12, "__fail__")(msg)  #185 (line in Coconut source)
        _coconut_case_item_3 = example  #186 (line in Coconut source)
        if _coconut.bool():  #186 (line in Coconut source)
            _coconut_case_example_13 = _coconut_sentinel  #186 (line in Coconut source)
            return type(_coconut_case_example_13)(error=ValueError(msg))  #186 (line in Coconut source)
        _coconut_case_example_14 = _coconut_sentinel  #187 (line in Coconut source)
        if _coconut_case_example_14 is Expected:  #187 (line in Coconut source)
            return Expected(error=ValueError(msg))  #187 (line in Coconut source)
        _coconut_case_item_4 = example  #188 (line in Coconut source)
        if _coconut.bool():  #188 (line in Coconut source)
            _coconut_case_example_15 = _coconut_sentinel  #188 (line in Coconut source)
            return rebuild(_coconut_case_example_15, ())  #188 (line in Coconut source)
        raise ValueError(msg)  #190 (line in Coconut source)


else:  #182 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    @_coconut_match_params('0 msg, example', {"msg": 'str', "example": 'T.Any', "return": 'T.Any'})  #182 (line in Coconut source)
    def fail_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #182 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #182 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #182 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #182 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #182 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #182 (line in Coconut source)
        if not _coconut_match_check_2:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #185 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #185 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_23  #185 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_24  #185 (line in Coconut source)
                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                    _coconut_match_check_2 = True  #185 (line in Coconut source)
            if _coconut_match_check_2:  #185 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #185 (line in Coconut source)
                example = _coconut_match_set_name_example  #185 (line in Coconut source)
                if (defines)(example, "__fail__"):  #185 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__fail__"))(msg)  #185 (line in Coconut source)
                else:  #185 (line in Coconut source)
                    _coconut_match_check_2 = False  #185 (line in Coconut source)

        if not _coconut_match_check_2:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #186 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #186 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_25  #186 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_26):  #186 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_26  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_2 = True  #186 (line in Coconut source)
            if _coconut_match_check_2:  #186 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #186 (line in Coconut source)
                example = _coconut_match_set_name_example  #186 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(error=ValueError(msg))  #186 (line in Coconut source)

        if not _coconut_match_check_2:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #187 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #187 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_27  #187 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_28  #187 (line in Coconut source)
                if not _coconut_match_kwargs:  #187 (line in Coconut source)
                    _coconut_match_check_2 = True  #187 (line in Coconut source)
            if _coconut_match_check_2:  #187 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #187 (line in Coconut source)
                example = _coconut_match_set_name_example  #187 (line in Coconut source)
                if example is Expected:  #187 (line in Coconut source)

                    return _coconut_tail_call_of(Expected)(error=ValueError(msg))  #187 (line in Coconut source)
                else:  #187 (line in Coconut source)
                    _coconut_match_check_2 = False  #187 (line in Coconut source)

        if not _coconut_match_check_2:  #188 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #188 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_29):  #188 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_29  #188 (line in Coconut source)
                    if not _coconut_match_kwargs:  #188 (line in Coconut source)
                        _coconut_match_check_2 = True  #188 (line in Coconut source)
            if _coconut_match_check_2:  #188 (line in Coconut source)
                example = _coconut_match_set_name_example  #188 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #188 (line in Coconut source)

        if not _coconut_match_check_2:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("msg" not in _coconut_match_kwargs):  #189 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[0]  #189 (line in Coconut source)
                if not _coconut_match_kwargs:  #189 (line in Coconut source)
                    _coconut_match_check_2 = True  #189 (line in Coconut source)
            if _coconut_match_check_2:  #189 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #189 (line in Coconut source)

                raise ValueError(msg)  #190 (line in Coconut source)



        if _coconut_match_check_2 is False:  #182 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fail_as', _coconut_match_args, _coconut_match_kwargs)  #182 (line in Coconut source)




if TYPE_CHECKING:  #193 (line in Coconut source)
    @_coconut_tco  #193 (line in Coconut source)
    def mempty_as(example: T.Any) -> T.Any:  #193 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #193 (line in Coconut source)

        _coconut_case_example_16 = example  #196 (line in Coconut source)
        if (defines)(_coconut_case_example_16, "__mempty__"):  #196 (line in Coconut source)
            return method(_coconut_case_example_16, "__mempty__")()  #196 (line in Coconut source)
        _coconut_case_example_17 = _coconut_sentinel  #197 (line in Coconut source)
        if _coconut_case_example_17 is None or _coconut_case_example_17 is type(None):  #197 (line in Coconut source)
            return None  #197 (line in Coconut source)
        _coconut_case_example_18 = _coconut_sentinel  #198 (line in Coconut source)
        if _is_plain_tuple(_coconut_case_example_18) and not (isinstance)(_coconut_case_example_18, type):  #199 (line in Coconut source)
            return tuple((mempty_as(x) for x in _coconut_case_example_18))  #200 (line in Coconut source)
        _coconut_case_item_5 = example  #201 (line in Coconut source)
        if _coconut.bool():  #201 (line in Coconut source)
            _coconut_case_example_19 = _coconut_sentinel  #201 (line in Coconut source)
            return const(mempty)  #201 (line in Coconut source)
        _coconut_case_example_20 = _coconut_sentinel  #202 (line in Coconut source)
        if _is_subtype(_coconut_case_example_20, (bool, int, float, complex)):  #202 (line in Coconut source)
            raise TypeError(  #203 (line in Coconut source)
                "numbers have multiple Monoid instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #204 (line in Coconut source)
        _coconut_case_item_6 = example  #206 (line in Coconut source)
        if _coconut.bool():  #206 (line in Coconut source)
            _coconut_case_example_21 = _coconut_sentinel  #206 (line in Coconut source)
            return rebuild(_coconut_case_example_21, ())  #206 (line in Coconut source)
        _coconut_case_example_22 = _coconut_sentinel  #207 (line in Coconut source)
        return noInstance("Monoid", _coconut_case_example_22)  #207 (line in Coconut source)


else:  #193 (line in Coconut source)
    @_coconut_tco  #193 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #193 (line in Coconut source)
    def mempty_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #193 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #193 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #193 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #193 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #193 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #193 (line in Coconut source)
        if not _coconut_match_check_3:  #196 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #196 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #196 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_30  #196 (line in Coconut source)
                if not _coconut_match_kwargs:  #196 (line in Coconut source)
                    _coconut_match_check_3 = True  #196 (line in Coconut source)
            if _coconut_match_check_3:  #196 (line in Coconut source)
                example = _coconut_match_set_name_example  #196 (line in Coconut source)
                if (defines)(example, "__mempty__"):  #196 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__mempty__"))()  #196 (line in Coconut source)
                else:  #196 (line in Coconut source)
                    _coconut_match_check_3 = False  #196 (line in Coconut source)

        if not _coconut_match_check_3:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #197 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #197 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_31  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  #197 (line in Coconut source)
                    _coconut_match_check_3 = True  #197 (line in Coconut source)
            if _coconut_match_check_3:  #197 (line in Coconut source)
                example = _coconut_match_set_name_example  #197 (line in Coconut source)
                if example is None or example is type(None):  #197 (line in Coconut source)

                    return None  #197 (line in Coconut source)
                else:  #197 (line in Coconut source)
                    _coconut_match_check_3 = False  #197 (line in Coconut source)

        if not _coconut_match_check_3:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #198 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_32  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_3 = True  #198 (line in Coconut source)
            if _coconut_match_check_3:  #198 (line in Coconut source)
                example = _coconut_match_set_name_example  #198 (line in Coconut source)
                if _is_plain_tuple(example) and not (isinstance)(example, type):  #199 (line in Coconut source)

                    return tuple((mempty_as(x) for x in example))  #200 (line in Coconut source)
                else:  #199 (line in Coconut source)
                    _coconut_match_check_3 = False  #198 (line in Coconut source)

        if not _coconut_match_check_3:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #201 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #201 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_33):  #201 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_33  #201 (line in Coconut source)
                    if not _coconut_match_kwargs:  #201 (line in Coconut source)
                        _coconut_match_check_3 = True  #201 (line in Coconut source)
            if _coconut_match_check_3:  #201 (line in Coconut source)
                example = _coconut_match_set_name_example  #201 (line in Coconut source)

                return const(mempty)  #201 (line in Coconut source)

        if not _coconut_match_check_3:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #202 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #202 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_34  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_3 = True  #202 (line in Coconut source)
            if _coconut_match_check_3:  #202 (line in Coconut source)
                example = _coconut_match_set_name_example  #202 (line in Coconut source)
                if _is_subtype(example, (bool, int, float, complex)):  #202 (line in Coconut source)

                    raise TypeError(  #203 (line in Coconut source)
                        "numbers have multiple Monoid instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #204 (line in Coconut source)
                else:  #202 (line in Coconut source)
                    _coconut_match_check_3 = False  #202 (line in Coconut source)

        if not _coconut_match_check_3:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #206 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #206 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_35):  #206 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_35  #206 (line in Coconut source)
                    if not _coconut_match_kwargs:  #206 (line in Coconut source)
                        _coconut_match_check_3 = True  #206 (line in Coconut source)
            if _coconut_match_check_3:  #206 (line in Coconut source)
                example = _coconut_match_set_name_example  #206 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #206 (line in Coconut source)

        if not _coconut_match_check_3:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #207 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #207 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_36  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_3 = True  #207 (line in Coconut source)
            if _coconut_match_check_3:  #207 (line in Coconut source)
                example = _coconut_match_set_name_example  #207 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Monoid", example)  #207 (line in Coconut source)



        if _coconut_match_check_3 is False:  #193 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mempty_as', _coconut_match_args, _coconut_match_kwargs)  #193 (line in Coconut source)




if TYPE_CHECKING:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    def empty_as(example: T.Any) -> T.Any:  #210 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #210 (line in Coconut source)

        _coconut_case_example_23 = example  #213 (line in Coconut source)
        if (defines)(_coconut_case_example_23, "__empty__"):  #213 (line in Coconut source)
            return method(_coconut_case_example_23, "__empty__")()  #213 (line in Coconut source)
        # (a monad transformer's: the inner monad's)
        _coconut_case_example_24 = _coconut_sentinel  #215 (line in Coconut source)
        if (defines)(_coconut_case_example_24, "__controlT__"):  #215 (line in Coconut source)
            return method(_coconut_case_example_24, "__controlT__")(  #215 (line in Coconut source)
                lambda _: empty)  #216 (line in Coconut source)
        _coconut_case_item_7 = example  #218 (line in Coconut source)
        if _coconut.bool():  #218 (line in Coconut source)
            _coconut_case_example_25 = _coconut_sentinel  #218 (line in Coconut source)
            return rebuild(_coconut_case_example_25, ())  #218 (line in Coconut source)
        _coconut_case_example_26 = _coconut_sentinel  #219 (line in Coconut source)
        return noInstance("Alternative", _coconut_case_example_26)  #219 (line in Coconut source)


else:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #210 (line in Coconut source)
    def empty_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #210 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #210 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #210 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #210 (line in Coconut source)
        if not _coconut_match_check_4:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #213 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #213 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_37  #213 (line in Coconut source)
                if not _coconut_match_kwargs:  #213 (line in Coconut source)
                    _coconut_match_check_4 = True  #213 (line in Coconut source)
            if _coconut_match_check_4:  #213 (line in Coconut source)
                example = _coconut_match_set_name_example  #213 (line in Coconut source)
                if (defines)(example, "__empty__"):  #213 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__empty__"))()  #213 (line in Coconut source)

                else:  #213 (line in Coconut source)
                    _coconut_match_check_4 = False  #213 (line in Coconut source)

        if not _coconut_match_check_4:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #215 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #215 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_38  #215 (line in Coconut source)
                if not _coconut_match_kwargs:  #215 (line in Coconut source)
                    _coconut_match_check_4 = True  #215 (line in Coconut source)
            if _coconut_match_check_4:  #215 (line in Coconut source)
                example = _coconut_match_set_name_example  #215 (line in Coconut source)
                if (defines)(example, "__controlT__"):  #215 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__controlT__"))(  #215 (line in Coconut source)
                        lambda _: empty)  #216 (line in Coconut source)
                else:  #215 (line in Coconut source)
                    _coconut_match_check_4 = False  #215 (line in Coconut source)

        if not _coconut_match_check_4:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #218 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #218 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_39):  #218 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_39  #218 (line in Coconut source)
                    if not _coconut_match_kwargs:  #218 (line in Coconut source)
                        _coconut_match_check_4 = True  #218 (line in Coconut source)
            if _coconut_match_check_4:  #218 (line in Coconut source)
                example = _coconut_match_set_name_example  #218 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #218 (line in Coconut source)

        if not _coconut_match_check_4:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #219 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_40  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_4 = True  #219 (line in Coconut source)
            if _coconut_match_check_4:  #219 (line in Coconut source)
                example = _coconut_match_set_name_example  #219 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Alternative", example)  #219 (line in Coconut source)



        if _coconut_match_check_4 is False:  #210 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def empty_as', _coconut_match_args, _coconut_match_kwargs)  #210 (line in Coconut source)




class Pure(_coconut.collections.namedtuple("Pure", ('val',)), Polymorphic):  #222 (line in Coconut source)
    """
    pure(x) before it knows what Applicative it's in;
    resolved using the __pure__ method (see asTypeOf)
    """  #226 (line in Coconut source)

    __slots__ = ()  #222 (line in Coconut source)
    _coconut_is_data = True  #222 (line in Coconut source)
    __match_args__ = ('val',)  #222 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #222 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #222 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #222 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #222 (line in Coconut source)
    def __eq__(self, other):  #222 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #222 (line in Coconut source)
    def __hash__(self):  #222 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #222 (line in Coconut source)
    if not TYPE_CHECKING:  #222 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #222 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #222 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #222 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #222 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (val,) = _coconut.data_field_getters(1)  #222 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #222 (line in Coconut source)

    @_coconut_tco  #228 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #228 (line in Coconut source)
        return _coconut_tail_call_of(pure_as)(self.val, example)  #229 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #231 (line in Coconut source)
        return Pure(func(self.val))  #232 (line in Coconut source)


    @_coconut_tco  #234 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #234 (line in Coconut source)
        return _coconut_tail_call_of(func)(self.val)  #235 (line in Coconut source)


    def __call__(self, *args: T.Any, **kwargs: T.Any) -> T.Any:  #237 (line in Coconut source)
        """pure in the function (reader) Applicative ignores its argument"""  #238 (line in Coconut source)
        return self.val  #239 (line in Coconut source)


    def __repr__(self) -> str:  #241 (line in Coconut source)
        return "pure(" + repr(self.val) + ")"  #242 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('val',))  #242 (line in Coconut source)

class Fail(_coconut.collections.namedtuple("Fail", ('msg',)), Polymorphic):  #245 (line in Coconut source)
    """
    fail(msg) before it knows what MonadFail it's in;
    resolved using the __fail__ method (see asTypeOf)
    """  #249 (line in Coconut source)

    __slots__ = ()  #245 (line in Coconut source)
    _coconut_is_data = True  #245 (line in Coconut source)
    __match_args__ = ('msg',)  #245 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #245 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #245 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #245 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #245 (line in Coconut source)
    def __eq__(self, other):  #245 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #245 (line in Coconut source)
    def __hash__(self):  #245 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #245 (line in Coconut source)
    if not TYPE_CHECKING:  #245 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #245 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #245 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #245 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #245 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #245 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #245 (line in Coconut source)

    @_coconut_tco  #251 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #251 (line in Coconut source)
        return _coconut_tail_call_of(fail_as)(self.msg, example)  #252 (line in Coconut source)


    def __bool__(self) -> bool:  #254 (line in Coconut source)
        return False  #254 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #256 (line in Coconut source)
        return self  #256 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #258 (line in Coconut source)
        return self  #258 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #260 (line in Coconut source)
        return []  #260 (line in Coconut source)


    def __repr__(self) -> str:  #262 (line in Coconut source)
        return "fail(" + repr(self.msg) + ")"  #263 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #263 (line in Coconut source)

class Deferred(_coconut.collections.namedtuple("Deferred", ('inner', 'op')), Polymorphic):  #266 (line in Coconut source)
    """
    The result of fmap, etc., on a placeholder that can't be applied until
    the placeholder's type is known (like lift(m) or liftIO(io)); resolving
    it resolves inner and then applies op.
    """  #271 (line in Coconut source)

    __slots__ = ()  #266 (line in Coconut source)
    _coconut_is_data = True  #266 (line in Coconut source)
    __match_args__ = ('inner', 'op')  #266 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #266 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #266 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #266 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #266 (line in Coconut source)
    def __eq__(self, other):  #266 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #266 (line in Coconut source)
    def __hash__(self):  #266 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #266 (line in Coconut source)
    if not TYPE_CHECKING:  #266 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #266 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #266 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #266 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #266 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, op,) = _coconut.data_field_getters(2)  #266 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #266 (line in Coconut source)

    @_coconut_tco  #273 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #273 (line in Coconut source)
        return _coconut_tail_call_of(_resolve_chain)(self, example)  #273 (line in Coconut source)


    @_coconut_tco  #275 (line in Coconut source)
    def resolve_with(self, inner: T.Any, example: T.Any) -> T.Any:  #275 (line in Coconut source)
        return _coconut_tail_call_of(self.op)(inner)  #275 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #277 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #278 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #280 (line in Coconut source)
        return DeferredBind(self, func)  #281 (line in Coconut source)


    def __repr__(self) -> str:  #283 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #283 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner', 'op'))  #283 (line in Coconut source)

class DeferredBind(_coconut.collections.namedtuple("DeferredBind", ('inner', 'func')), Polymorphic):  #286 (line in Coconut source)
    """
    Like Deferred, for bind: what func returns is resolved at the same type
    as inner, so it's clear by then that it's in that monad.
    """  #290 (line in Coconut source)

    __slots__ = ()  #286 (line in Coconut source)
    _coconut_is_data = True  #286 (line in Coconut source)
    __match_args__ = ('inner', 'func')  #286 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #286 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #286 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #286 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #286 (line in Coconut source)
    def __eq__(self, other):  #286 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #286 (line in Coconut source)
    def __hash__(self):  #286 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #286 (line in Coconut source)
    if not TYPE_CHECKING:  #286 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #286 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #286 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #286 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #286 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, func,) = _coconut.data_field_getters(2)  #286 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #286 (line in Coconut source)

    @_coconut_tco  #292 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #292 (line in Coconut source)
        return _coconut_tail_call_of(_resolve_chain)(self, example)  #292 (line in Coconut source)


    @_coconut_tco  #294 (line in Coconut source)
    def resolve_with(self, inner: T.Any, example: T.Any) -> T.Any:  #294 (line in Coconut source)
        return _coconut_tail_call_of((bind))(inner, (_coconut_base_compose(self.func, (_coconut_complex_partial(asTypeOf, {1: example}, 2, ()), 0, False))))  #295 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #297 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #298 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #300 (line in Coconut source)
        return DeferredBind(self, func)  #301 (line in Coconut source)


    def __repr__(self) -> str:  #303 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #303 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner', 'func'))  #303 (line in Coconut source)

def _resolve_chain(x: T.Any, example: T.Any) -> T.Any:  #306 (line in Coconut source)
    """
    Resolves what the innermost of some Deferreds is about, and then does what
    each of them is for: mapM makes as many as there are elements, so they
    can't resolve each other.
    """  #311 (line in Coconut source)
    links = (  #312 (line in Coconut source)
        (list)(  #316 (line in Coconut source)
        (takewhile)(_coconut_complex_partial(isinstance, {1: (Deferred, DeferredBind)}, 2, ()),  #315 (line in Coconut source)
        (iterate)(((lambda _coconut_obj: _coconut_obj.inner) if TYPE_CHECKING else _coconut.operator.attrgetter("inner")), x))))  #314 (line in Coconut source)
    return reduce(  #318 (line in Coconut source)
        lambda inner, link: (asTypeOf)(link.resolve_with(inner, example), example),  #319 (line in Coconut source)
        reversed(links),  #320 (line in Coconut source)
        (asTypeOf)(links[-1].inner, example))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve_chain)  #306 (line in Coconut source)


class ByType(_coconut.collections.namedtuple("ByType", ('name', 'at')), Polymorphic):  #325 (line in Coconut source)
    """
    A class method's result before its type is known, for methods that the
    prelude looks up with a function: at(example) gives it at a type.
    """  #329 (line in Coconut source)

    __slots__ = ()  #325 (line in Coconut source)
    _coconut_is_data = True  #325 (line in Coconut source)
    __match_args__ = ('name', 'at')  #325 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #325 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #325 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #325 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #325 (line in Coconut source)
    def __eq__(self, other):  #325 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #325 (line in Coconut source)
    def __hash__(self):  #325 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #325 (line in Coconut source)
    if not TYPE_CHECKING:  #325 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #325 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #325 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #325 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #325 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, at,) = _coconut.data_field_getters(2)  #325 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #325 (line in Coconut source)

    @_coconut_tco  #331 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #331 (line in Coconut source)
        return _coconut_tail_call_of(self.at)(example)  #332 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #334 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #335 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #337 (line in Coconut source)
        return DeferredBind(self, func)  #338 (line in Coconut source)


    def __repr__(self) -> str:  #340 (line in Coconut source)
        return f"<{self.name}>"  #340 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'at'))  #340 (line in Coconut source)

class Lift(_coconut.collections.namedtuple("Lift", ('m',)), Polymorphic):  #343 (line in Coconut source)
    """
    lift(m) before it knows what monad transformer it's lifting into;
    resolved using the __lift__ method (see asTypeOf)
    """  #347 (line in Coconut source)

    __slots__ = ()  #343 (line in Coconut source)
    _coconut_is_data = True  #343 (line in Coconut source)
    __match_args__ = ('m',)  #343 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #343 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #343 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #343 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #343 (line in Coconut source)
    def __eq__(self, other):  #343 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #343 (line in Coconut source)
    def __hash__(self):  #343 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #343 (line in Coconut source)
    if not TYPE_CHECKING:  #343 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #343 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #343 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #343 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #343 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #343 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #343 (line in Coconut source)

    @_coconut_tco  #349 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #349 (line in Coconut source)
        if (defines)(example, "__lift__"):  #352 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__lift__"))(self.m)  #351 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadTrans", example)  #353 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #356 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #357 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #359 (line in Coconut source)
        return DeferredBind(self, func)  #360 (line in Coconut source)


    def __repr__(self) -> str:  #362 (line in Coconut source)
        return "lift(" + repr(self.m) + ")"  #362 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m',))  #362 (line in Coconut source)

class LiftIO(_coconut.collections.namedtuple("LiftIO", ('io',)), Polymorphic):  #365 (line in Coconut source)
    """
    liftIO(io) before it knows what monad it's lifting into;
    resolved using the __liftIO__ method (see asTypeOf)
    """  #369 (line in Coconut source)

    __slots__ = ()  #365 (line in Coconut source)
    _coconut_is_data = True  #365 (line in Coconut source)
    __match_args__ = ('io',)  #365 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #365 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #365 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #365 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #365 (line in Coconut source)
    def __eq__(self, other):  #365 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #365 (line in Coconut source)
    def __hash__(self):  #365 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #365 (line in Coconut source)
    if not TYPE_CHECKING:  #365 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #365 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #365 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #365 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #365 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (io,) = _coconut.data_field_getters(1)  #365 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #365 (line in Coconut source)

    @_coconut_tco  #371 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #371 (line in Coconut source)
        if (defines)(example, "__liftIO__"):  #374 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__liftIO__"))(self.io)  #373 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadIO", example)  #375 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #378 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #379 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #381 (line in Coconut source)
        return DeferredBind(self, func)  #382 (line in Coconut source)


    def __repr__(self) -> str:  #384 (line in Coconut source)
        return "liftIO(" + repr(self.io) + ")"  #384 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('io',))  #384 (line in Coconut source)

def lift(m: T.Any) -> T.Any:  #387 (line in Coconut source)
    """
    lift :: (MonadTrans t, Monad m) => m a -> t m a
    -- lift is overridden by the static __lift__ method of monad transformers
    """  #391 (line in Coconut source)
    return Lift(m)  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift)  #387 (line in Coconut source)


def liftIO(io: T.Any) -> T.Any:  #395 (line in Coconut source)
    """
    liftIO :: MonadIO m => IO a -> m a
    -- liftIO is overridden by the static __liftIO__ method (which IO and
    --  the monad transformers define)
    """  #400 (line in Coconut source)
    return LiftIO(io)  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIO)  #395 (line in Coconut source)


class Mempty(_coconut.collections.namedtuple("Mempty", ()), Polymorphic):  #404 (line in Coconut source)
    """
    mempty before it knows what Monoid it's in;
    resolved using the __mempty__ method (see asTypeOf)
    """  #408 (line in Coconut source)

    __slots__ = ()  #404 (line in Coconut source)
    _coconut_is_data = True  #404 (line in Coconut source)
    __match_args__ = ()  #404 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #404 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #404 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #404 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #404 (line in Coconut source)
    def __eq__(self, other):  #404 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #404 (line in Coconut source)
    def __hash__(self):  #404 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #404 (line in Coconut source)
    if not TYPE_CHECKING:  #404 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #404 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #404 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #404 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #404 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #404 (line in Coconut source)

    @_coconut_tco  #410 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #410 (line in Coconut source)
        return _coconut_tail_call_of(mempty_as)(example)  #411 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> T.Any:  #413 (line in Coconut source)
        return other  #413 (line in Coconut source)


    def __repr__(self) -> str:  #415 (line in Coconut source)
        return "mempty"  #415 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #415 (line in Coconut source)

class Empty(_coconut.collections.namedtuple("Empty", ()), Polymorphic):  #418 (line in Coconut source)
    """
    empty before it knows what Alternative it's in;
    resolved using the __empty__ method (see asTypeOf)
    """  #422 (line in Coconut source)

    __slots__ = ()  #418 (line in Coconut source)
    _coconut_is_data = True  #418 (line in Coconut source)
    __match_args__ = ()  #418 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #418 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #418 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #418 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #418 (line in Coconut source)
    def __eq__(self, other):  #418 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #418 (line in Coconut source)
    def __hash__(self):  #418 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #418 (line in Coconut source)
    if not TYPE_CHECKING:  #418 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #418 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #418 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #418 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #418 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #418 (line in Coconut source)

    @_coconut_tco  #424 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #424 (line in Coconut source)
        return _coconut_tail_call_of(empty_as)(example)  #425 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #427 (line in Coconut source)
        return self  #427 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #429 (line in Coconut source)
        return self  #429 (line in Coconut source)


    def __alt__(self, other: T.Any) -> T.Any:  #431 (line in Coconut source)
        return other  #431 (line in Coconut source)


    def __repr__(self) -> str:  #433 (line in Coconut source)
        return "empty"  #433 (line in Coconut source)


    #: mempty :: Monoid a => a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #433 (line in Coconut source)

mempty: T.Any = Mempty()  #437 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #437 (line in Coconut source)

#: empty :: Alternative f => f a
empty: T.Any = Empty()  #440 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #440 (line in Coconut source)


def pure(x: T.Any) -> T.Any:  #443 (line in Coconut source)
    """
    pure :: Applicative f => a -> f a
    -- pure is overridden by the __pure__ method;
    --  until it meets a value of a concrete Applicative,
    --  pure(x) is a placeholder that acts like any Applicative
    """  #449 (line in Coconut source)
    return Pure(x)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure)  #443 (line in Coconut source)


return_ = pure  #453 (line in Coconut source)


def fail(msg: str) -> T.Any:  #456 (line in Coconut source)
    """
    fail :: MonadFail m => String -> m a
    -- fail is overridden by the __fail__ method
    """  #460 (line in Coconut source)
    return Fail(msg)  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail)  #456 (line in Coconut source)


_RESOLUTION_LIMIT = 8  #464 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #467 (line in Coconut source)

@_coconut_tco  #472 (line in Coconut source)
def asTypeOf(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #467 (line in Coconut source)
    """
    asTypeOf :: a -> a -> a
    -- asTypeOf(x, y) is x, but with the placeholders pure(...), fail(...),
    --  mempty, and empty resolved to the type of y
    """  #472 (line in Coconut source)
    if (isinstance)(x, (Polymorphic, Generalizable)):  #473 (line in Coconut source)
        return _coconut_tail_call_of(_resolve)(x, y)  #474 (line in Coconut source)
    return x  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTypeOf)  #467 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def _resolve(x: T.Any, y: T.Any, depth: int=0) -> T.Any:  #478 (line in Coconut source)
    while True:  #478 (line in Coconut source)
        if (  #479 (line in Coconut source)
            depth < _RESOLUTION_LIMIT  #480 (line in Coconut source)
            and (isinstance)(x, Polymorphic) and  #481 (line in Coconut source)
            not (isinstance)(y, Polymorphic)):  #482 (line in Coconut source)
            try:  #484 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #484 (line in Coconut source)
            except _coconut.NameError:  #484 (line in Coconut source)
                _coconut_tre_check_0 = False  #484 (line in Coconut source)
            if _coconut_tre_check_0:  #484 (line in Coconut source)
                (x, y, depth,) = (x.resolve_as(y), y, depth + 1,)  #484 (line in Coconut source)
                continue  #484 (line in Coconut source)
            else:  #484 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.resolve_as(y), y, depth + 1)  #484 (line in Coconut source)

        if (  #485 (line in Coconut source)
            (isinstance)(x, Generalizable) and  #486 (line in Coconut source)
            not (isinstance)(y, type(x)) and  #487 (line in Coconut source)
            (defines)(y, "__lift__")):  #488 (line in Coconut source)
            try:  #490 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #490 (line in Coconut source)
            except _coconut.NameError:  #490 (line in Coconut source)
                _coconut_tre_check_0 = False  #490 (line in Coconut source)
            if _coconut_tre_check_0:  #490 (line in Coconut source)
                (x, y, depth,) = (x.generalize(), y, depth,)  #490 (line in Coconut source)
                continue  #490 (line in Coconut source)
            else:  #490 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.generalize(), y, depth)  #490 (line in Coconut source)

        return x  #491 (line in Coconut source)
        return None  #478 (line in Coconut source)


_coconut_recursive_func_0 = _resolve  #478 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve)  #478 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #494 (line in Coconut source)

def asActionOf(x: _coconut_typevar_A_2, example: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #494 (line in Coconut source)
    """asTypeOf, for running actions, where it's a mistake if x turns out to be something else."""  #495 (line in Coconut source)
    resolved = (asTypeOf)(x, example)  #496 (line in Coconut source)
    if (isinstance)(resolved, type(example)):  #497 (line in Coconut source)
        return resolved  #498 (line in Coconut source)
    hint = (  #499 (line in Coconut source)
        "an action of the monad inside a transformer needs lift or liftIO"  #500 (line in Coconut source)
        if (defines)(resolved, "__bind__")  #501 (line in Coconut source)
        else (  #502 (line in Coconut source)
            "to make a plain value into an action, use pure(value); if it's the result of an await, await binds "  #503 (line in Coconut source)
            + "tighter than any operator, so put parentheses around all of the action, as in await (m `catch` f)"))  #504 (line in Coconut source)
    raise TypeError(  #507 (line in Coconut source)
        f"expected an action of {type(example).__name__}, but got {resolved!r} ({hint})")  #508 (line in Coconut source)


# Functor:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asActionOf)  #494 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #515 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #515 (line in Coconut source)
class SupportsFmap(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #515 (line in Coconut source)
    """Anything with an __fmap__ method."""  #516 (line in Coconut source)
    def __fmap__(self, func: _coconut_typevar_F_0, /) -> _coconut_typevar_R_0:  #517 (line in Coconut source)
        return bot  #517 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #517 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #517 (line in Coconut source)

if TYPE_CHECKING:  #520 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #520 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #520 (line in Coconut source)
    _coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #520 (line in Coconut source)
    _coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #520 (line in Coconut source)
    @_coconut.typing.overload  #520 (line in Coconut source)
    @_coconut_tco  #520 (line in Coconut source)
    def fmap(func: _coconut_typevar_F_1, obj: SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #520 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #520 (line in Coconut source)

        # (for a func like Just whose own type variables pyright can't solve in the overload above)
        if _coconut.bool():  #535 (line in Coconut source)
            raise _coconut.NotImplementedError  #535 (line in Coconut source)
        if _coconut.bool():  #536 (line in Coconut source)
            _coconut_case_obj_0 = _coconut_sentinel  #536 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #536 (line in Coconut source)
                raise _coconut.NotImplementedError  #536 (line in Coconut source)
        if _coconut.bool():  #539 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut_case_obj_1 = _coconut_sentinel  #539 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #539 (line in Coconut source)
        _coconut_case_item_8 = obj  #540 (line in Coconut source)
        if _coconut.bool():  #540 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_sentinel  #540 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #543 (line in Coconut source)
        # (what a dict's keys(), values(), and items() give can't be made from anything else)
        _coconut_case_instance_0 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_0):  #545 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut_case_obj_3 = _coconut_sentinel  #545 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #545 (line in Coconut source)
        # (Coconut's fmap maps a Mapping's items and rebuilds it; Haskell's maps its values)
        _coconut_case_instance_1 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_1):  #547 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut_case_obj_4 = _coconut_sentinel  #547 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #549 (line in Coconut source)
                raise _coconut.NotImplementedError  #549 (line in Coconut source)
        raise _coconut.NotImplementedError  #551 (line in Coconut source)
    @_coconut.typing.overload  #520 (line in Coconut source)
    @_coconut_tco  #520 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #520 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #520 (line in Coconut source)

        if _coconut.bool():  #535 (line in Coconut source)
            raise _coconut.NotImplementedError  #535 (line in Coconut source)
        if _coconut.bool():  #536 (line in Coconut source)
            _coconut_case_obj_0 = _coconut_sentinel  #536 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #536 (line in Coconut source)
                raise _coconut.NotImplementedError  #536 (line in Coconut source)
        if _coconut.bool():  #539 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut_case_obj_1 = _coconut_sentinel  #539 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #539 (line in Coconut source)
        _coconut_case_item_9 = obj  #540 (line in Coconut source)
        if _coconut.bool():  #540 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_sentinel  #540 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #543 (line in Coconut source)

        _coconut_case_instance_2 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_2):  #545 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut_case_obj_3 = _coconut_sentinel  #545 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #545 (line in Coconut source)

        _coconut_case_instance_3 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_3):  #547 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut_case_obj_4 = _coconut_sentinel  #547 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #549 (line in Coconut source)
                raise _coconut.NotImplementedError  #549 (line in Coconut source)
        raise _coconut.NotImplementedError  #551 (line in Coconut source)
    @_coconut.typing.overload  #520 (line in Coconut source)
    @_coconut_tco  #520 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Sequence[_coconut_typevar_A_3]) -> _coconut.typing.Sequence[_coconut_typevar_B_0]:  #520 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #520 (line in Coconut source)

        if _coconut.bool():  #535 (line in Coconut source)
            raise _coconut.NotImplementedError  #535 (line in Coconut source)
        if _coconut.bool():  #536 (line in Coconut source)
            _coconut_case_obj_0 = obj  #536 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #536 (line in Coconut source)
                raise _coconut.NotImplementedError  #536 (line in Coconut source)
        if _coconut.bool():  #539 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut_case_obj_1 = obj  #539 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #539 (line in Coconut source)
        _coconut_case_item_10 = obj  #540 (line in Coconut source)
        if _coconut.bool():  #540 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_case_item_10  #543 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #543 (line in Coconut source)

        _coconut_case_instance_4 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_4):  #545 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut_case_obj_3 = obj  #545 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #545 (line in Coconut source)

        _coconut_case_instance_5 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_5):  #547 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut_case_obj_4 = obj  #549 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #549 (line in Coconut source)
                raise _coconut.NotImplementedError  #549 (line in Coconut source)
        raise _coconut.NotImplementedError  #551 (line in Coconut source)
    @_coconut.typing.overload  #520 (line in Coconut source)
    @_coconut_tco  #520 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[str], str], obj: str) -> str:  #520 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #520 (line in Coconut source)

        if _coconut.bool():  #535 (line in Coconut source)
            raise _coconut.NotImplementedError  #535 (line in Coconut source)
        if _coconut.bool():  #536 (line in Coconut source)
            _coconut_case_obj_0 = obj  #536 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #536 (line in Coconut source)
                raise _coconut.NotImplementedError  #536 (line in Coconut source)
        if _coconut.bool():  #539 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut_case_obj_1 = obj  #539 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #539 (line in Coconut source)
        _coconut_case_item_11 = obj  #540 (line in Coconut source)
        if _coconut.bool():  #540 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_case_item_11  #543 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #543 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_6):  #545 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut_case_obj_3 = obj  #545 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #545 (line in Coconut source)

        _coconut_case_instance_7 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_7):  #547 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut_case_obj_4 = obj  #549 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #549 (line in Coconut source)
                raise _coconut.NotImplementedError  #549 (line in Coconut source)
        raise _coconut.NotImplementedError  #551 (line in Coconut source)
    @_coconut.typing.overload  #520 (line in Coconut source)
    @_coconut_tco  #520 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: T.Tuple[_coconut_typevar_A_3, ...]) -> T.Tuple[_coconut_typevar_B_0, ...]:  #520 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #520 (line in Coconut source)

        if _coconut.bool():  #535 (line in Coconut source)
            raise _coconut.NotImplementedError  #535 (line in Coconut source)
        if _coconut.bool():  #536 (line in Coconut source)
            _coconut_case_obj_0 = _coconut_sentinel  #536 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #536 (line in Coconut source)
                raise _coconut.NotImplementedError  #536 (line in Coconut source)
        if _coconut.bool():  #539 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut_case_obj_1 = _coconut_sentinel  #539 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #539 (line in Coconut source)
        _coconut_case_item_12 = obj  #540 (line in Coconut source)
        if _coconut.bool():  #540 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_sentinel  #540 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #543 (line in Coconut source)

        _coconut_case_instance_8 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_8):  #545 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut_case_obj_3 = _coconut_sentinel  #545 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #545 (line in Coconut source)

        _coconut_case_instance_9 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_9):  #547 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut_case_obj_4 = _coconut_sentinel  #547 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #549 (line in Coconut source)
                raise _coconut.NotImplementedError  #549 (line in Coconut source)
        raise _coconut.NotImplementedError  #551 (line in Coconut source)
    @_coconut.typing.overload  #520 (line in Coconut source)
    @_coconut_tco  #520 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #520 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #520 (line in Coconut source)

        if _coconut.bool():  #535 (line in Coconut source)
            raise _coconut.NotImplementedError  #535 (line in Coconut source)
        if _coconut.bool():  #536 (line in Coconut source)
            _coconut_case_obj_0 = obj  #536 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #536 (line in Coconut source)
                raise _coconut.NotImplementedError  #536 (line in Coconut source)
        if _coconut.bool():  #539 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut_case_obj_1 = obj  #539 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #539 (line in Coconut source)
        _coconut_case_item_13 = obj  #540 (line in Coconut source)
        if _coconut.bool():  #540 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_case_item_13  #543 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #543 (line in Coconut source)

        _coconut_case_instance_10 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_10):  #545 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut_case_obj_3 = obj  #545 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #545 (line in Coconut source)

        _coconut_case_instance_11 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_11):  #547 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut_case_obj_4 = obj  #549 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #549 (line in Coconut source)
                raise _coconut.NotImplementedError  #549 (line in Coconut source)
        raise _coconut.NotImplementedError  #551 (line in Coconut source)
    @_coconut.typing.overload  #520 (line in Coconut source)
    @_coconut_tco  #520 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Callable[..., _coconut_typevar_A_3]) -> _coconut.typing.Callable[..., _coconut_typevar_B_0]:  #520 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #520 (line in Coconut source)

        if _coconut.bool():  #535 (line in Coconut source)
            raise _coconut.NotImplementedError  #535 (line in Coconut source)
        if _coconut.bool():  #536 (line in Coconut source)
            _coconut_case_obj_0 = obj  #536 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #536 (line in Coconut source)
                raise _coconut.NotImplementedError  #536 (line in Coconut source)
        if _coconut.bool():  #539 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut_case_obj_1 = obj  #539 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #539 (line in Coconut source)
        _coconut_case_item_14 = obj  #540 (line in Coconut source)
        if _coconut.bool():  #540 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_case_item_14  #543 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #543 (line in Coconut source)

        _coconut_case_instance_12 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_12):  #545 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut_case_obj_3 = obj  #545 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #545 (line in Coconut source)

        _coconut_case_instance_13 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_13):  #547 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut_case_obj_4 = obj  #549 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #549 (line in Coconut source)
                raise _coconut.NotImplementedError  #549 (line in Coconut source)
        raise _coconut.NotImplementedError  #551 (line in Coconut source)
    @_coconut.typing.overload  #520 (line in Coconut source)
    @_coconut_tco  #520 (line in Coconut source)
    def fmap(func: T.Any, obj: T.Any) -> T.Any:  #520 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #520 (line in Coconut source)

        _coconut_case_item_15 = obj  #535 (line in Coconut source)
        if _coconut.bool():  #535 (line in Coconut source)
            raise _coconut.NotImplementedError  #535 (line in Coconut source)
        _coconut_case_item_16 = obj  #536 (line in Coconut source)
        if _coconut.bool():  #536 (line in Coconut source)
            _coconut_case_obj_0 = _coconut_sentinel  #536 (line in Coconut source)
            _coconut_case_func_0 = func  #536 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #536 (line in Coconut source)
                raise _coconut.NotImplementedError  #536 (line in Coconut source)
        _coconut_case_item_17 = obj  #539 (line in Coconut source)
        if _coconut.bool():  #539 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #539 (line in Coconut source)
            _coconut_case_obj_1 = _coconut_sentinel  #539 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #539 (line in Coconut source)
        _coconut_case_item_18 = obj  #540 (line in Coconut source)
        if _coconut.bool():  #540 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_sentinel  #540 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #543 (line in Coconut source)

        _coconut_case_instance_14 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_14):  #545 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #545 (line in Coconut source)
            _coconut_case_obj_3 = _coconut_sentinel  #545 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #545 (line in Coconut source)

        _coconut_case_item_19 = obj  #547 (line in Coconut source)
        _coconut_case_instance_15 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
        if _coconut.bool():  #547 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #547 (line in Coconut source)
            _coconut_case_obj_4 = _coconut_sentinel  #547 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_19, _coconut_case_instance_15)  #549 (line in Coconut source)
            _coconut_case_func_1 = func  #549 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #549 (line in Coconut source)
                raise _coconut.NotImplementedError  #549 (line in Coconut source)
        raise _coconut.NotImplementedError  #551 (line in Coconut source)
    @_coconut_tco  #520 (line in Coconut source)
    def fmap(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #520 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #520 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #520 (line in Coconut source)
else:  #520 (line in Coconut source)
    @_coconut_tco  #520 (line in Coconut source)
    @_coconut_match_params(('0 func, obj', '1 _coconut_match_arg_0, obj'))  #520 (line in Coconut source)
    def fmap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #520 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #520 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #520 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #520 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #520 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #520 (line in Coconut source)
        if not _coconut_match_check_5:  #535 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #535 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #535 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #535 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #535 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_41  #535 (line in Coconut source)
                if (declares)(_coconut_match_temp_42, "__fmap__"):  #535 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_42  #535 (line in Coconut source)
                    if not _coconut_match_kwargs:  #535 (line in Coconut source)
                        _coconut_match_check_5 = True  #535 (line in Coconut source)
            if _coconut_match_check_5:  #535 (line in Coconut source)
                func = _coconut_match_set_name_func  #535 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #535 (line in Coconut source)

                return _coconut_tail_call_of(method(obj, "__fmap__"))(func)  #535 (line in Coconut source)

        if not _coconut_match_check_5:  #536 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #536 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #536 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #536 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #536 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_43  #536 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_44):  #536 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_44  #536 (line in Coconut source)
                    if not _coconut_match_kwargs:  #536 (line in Coconut source)
                        _coconut_match_check_5 = True  #536 (line in Coconut source)
            if _coconut_match_check_5:  #536 (line in Coconut source)
                func = _coconut_match_set_name_func  #536 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #536 (line in Coconut source)
                if not (defines)(obj, "__fmap__"):  #536 (line in Coconut source)
                    # (a String is a list of Chars, so this gives back a str only for Char results,
                    return _coconut_forward_compose(obj, func)  #536 (line in Coconut source)

                #  where Coconut's fmap would join longer strs or raise on anything else)
                else:  #536 (line in Coconut source)
                    _coconut_match_check_5 = False  #536 (line in Coconut source)

        if not _coconut_match_check_5:  #539 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #539 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #539 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #539 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #539 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_45  #539 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_46, (str, bytes, bytearray)):  #539 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_46  #539 (line in Coconut source)
                    if not _coconut_match_kwargs:  #539 (line in Coconut source)
                        _coconut_match_check_5 = True  #539 (line in Coconut source)
            if _coconut_match_check_5:  #539 (line in Coconut source)
                func = _coconut_match_set_name_func  #539 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #539 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(obj, map(func, obj))  #539 (line in Coconut source)

        if not _coconut_match_check_5:  #540 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #540 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #540 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #540 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_47  #540 (line in Coconut source)
                if not _coconut_match_kwargs:  #540 (line in Coconut source)
                    _coconut_match_check_5 = True  #540 (line in Coconut source)
            if _coconut_match_check_5:  #540 (line in Coconut source)
                _coconut_match_check_5 = False  #540 (line in Coconut source)
                if not _coconut_match_check_5:  #540 (line in Coconut source)
                    if _coconut_match_temp_47 is None:  #540 (line in Coconut source)
                        _coconut_match_check_5 = True  #540 (line in Coconut source)

                if not _coconut_match_check_5:  #540 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_47, (int, float, complex)):  #540 (line in Coconut source)
                        _coconut_match_check_5 = True  #540 (line in Coconut source)

            if _coconut_match_check_5:  #540 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #540 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Functor", obj)  #543 (line in Coconut source)


        if not _coconut_match_check_5:  #545 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #545 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #545 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #545 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #545 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_48  #545 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_49, _MappingView):  #545 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_49  #545 (line in Coconut source)
                    if not _coconut_match_kwargs:  #545 (line in Coconut source)
                        _coconut_match_check_5 = True  #545 (line in Coconut source)
            if _coconut_match_check_5:  #545 (line in Coconut source)
                func = _coconut_match_set_name_func  #545 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #545 (line in Coconut source)

                return list(map(func, obj))  #545 (line in Coconut source)


        if not _coconut_match_check_5:  #547 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #547 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #547 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #547 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #547 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_50  #547 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_51, _Mapping):  #547 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_51  #547 (line in Coconut source)
                    if not _coconut_match_kwargs:  #547 (line in Coconut source)
                        _coconut_match_check_5 = True  #547 (line in Coconut source)
            if _coconut_match_check_5:  #547 (line in Coconut source)
                func = _coconut_match_set_name_func  #547 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #547 (line in Coconut source)
                if not (defines)(obj, "__fmap__"):  #549 (line in Coconut source)

                    if TYPE_CHECKING:  #547 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #550 (line in Coconut source)
                    else:  #547 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #547 (line in Coconut source)
                        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #547 (line in Coconut source)
                            if TYPE_CHECKING:  #547 (line in Coconut source)
                                _coconut_match_set_name_k = _coconut_sentinel  #547 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_sentinel  #547 (line in Coconut source)
                                k = _coconut_sentinel  #547 (line in Coconut source)
                                v = _coconut_sentinel  #547 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #550 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #547 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #547 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((k, v))', _coconut_match_args, _coconut_match_kwargs)  #547 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut_match_args[0]  #547 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_52) == 2)):  #547 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((k, v))', _coconut_match_args, _coconut_match_kwargs)  #547 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_52[0]  #547 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_52[1]  #547 (line in Coconut source)
                            if _coconut_match_kwargs:  #547 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((k, v))', _coconut_match_args, _coconut_match_kwargs)  #547 (line in Coconut source)
                            k = _coconut_match_set_name_k  #547 (line in Coconut source)
                            v = _coconut_match_set_name_v  #547 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #547 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((k, v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #547 (line in Coconut source)
                            return (k, func(v))  #550 (line in Coconut source)

                    return _coconut_tail_call_of(_builtin_fmap)((((lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), obj)  #550 (line in Coconut source)
                else:  #547 (line in Coconut source)
                    _coconut_match_check_5 = False  #547 (line in Coconut source)

        if not _coconut_match_check_5:  #551 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #551 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #551 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #551 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #551 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_53  #551 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_54  #551 (line in Coconut source)
                if not _coconut_match_kwargs:  #551 (line in Coconut source)
                    _coconut_match_check_5 = True  #551 (line in Coconut source)
            if _coconut_match_check_5:  #551 (line in Coconut source)
                func = _coconut_match_set_name_func  #551 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #551 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_fmap)(func, obj)  #551 (line in Coconut source)



        if _coconut_match_check_5 is False:  #520 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\fmap[A, B, R, F]', _coconut_match_args, _coconut_match_kwargs)  #520 (line in Coconut source)




@_coconut_tco  #554 (line in Coconut source)
def fmapConst(x: T.Any, obj: T.Any) -> T.Any:  #554 (line in Coconut source)
    """
    fmapConst :: Functor f => a -> f b -> f a
    fmapConst = (<$)
    """  #558 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(x), obj)  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConst)  #554 (line in Coconut source)


@_coconut_tco  #562 (line in Coconut source)
def fmapFlipped(obj: T.Any, func: T.Any) -> T.Any:  #562 (line in Coconut source)
    """
    import Data.Functor
    fmapFlipped :: Functor f => f a -> (a -> b) -> f b
    fmapFlipped = (<&>)
    """  #567 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, obj)  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapFlipped)  #562 (line in Coconut source)


@_coconut_tco  #571 (line in Coconut source)
def fmapConstFlipped(obj: T.Any, x: T.Any) -> T.Any:  #571 (line in Coconut source)
    """
    import Data.Functor
    fmapConstFlipped :: Functor f => f a -> b -> f b
    fmapConstFlipped = ($>)
    """  #576 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)(x, obj)  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConstFlipped)  #571 (line in Coconut source)


@_coconut_tco  #580 (line in Coconut source)
def void(obj: T.Any) -> T.Any:  #580 (line in Coconut source)
    """
    import Data.Functor
    void :: Functor f => f a -> f ()
    """  #584 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)((), obj)  #585 (line in Coconut source)


# Applicative:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(void)  #580 (line in Coconut source)


@_coconut_tco  #591 (line in Coconut source)
def ap(fs: T.Any, xs: T.Any) -> T.Any:  #591 (line in Coconut source)
    """
    ap :: Applicative f => f (a -> b) -> f a -> f b
    ap = (<*>)
    -- ap is overridden by the __ap__ method;
    --  the default implementation uses bind and fmap
    """  #597 (line in Coconut source)
    if (isinstance)(fs, Generalizable) and (defines)(fs, "__ap__"):  #598 (line in Coconut source)
        return _coconut_tail_call_of(method(fs, "__ap__"))(xs)  #599 (line in Coconut source)
    if (isinstance)(fs, Generalizable) or (isinstance)(xs, Generalizable):  #600 (line in Coconut source)
        # (a placeholder shouldn't resolve to these, since the result might be in a transformer)
        return _coconut_tail_call_of((bind))(fs, (lambda f: fmap(f, xs)))  #602 (line in Coconut source)
    resolved_fs = (asTypeOf)(fs, xs)  #603 (line in Coconut source)
    resolved_xs = (asTypeOf)(xs, resolved_fs)  #604 (line in Coconut source)
    if (defines)(resolved_fs, "__ap__"):  #605 (line in Coconut source)
        return _coconut_tail_call_of(method(resolved_fs, "__ap__"))(resolved_xs)  #606 (line in Coconut source)
    return _coconut_tail_call_of((bind))(resolved_fs, (lambda f: fmap(f, resolved_xs)))  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap)  #591 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #610 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #610 (line in Coconut source)

@_coconut_tco  #613 (line in Coconut source)
def liftA(func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_1], xs: T.Any) -> T.Any:  #610 (line in Coconut source)
    """
    liftA :: Applicative f => (a -> b) -> f a -> f b
    """  #613 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, xs)  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA)  #610 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #617 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #617 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #617 (line in Coconut source)

@_coconut_tco  #621 (line in Coconut source)
def liftA2(func: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_B_2], _coconut_typevar_C_0], xs: T.Any, ys: T.Any) -> T.Any:  #617 (line in Coconut source)
    """
    liftA2 :: Applicative f => (a -> b -> c) -> f a -> f b -> f c
    -- func should be a two-argument (uncurried) function
    """  #621 (line in Coconut source)
    return _coconut_tail_call_of((ap))(fmap(_coconut_partial(_coconut_partial, func), xs), ys)  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2)  #617 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #625 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #625 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #625 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #625 (line in Coconut source)

@_coconut_tco  #628 (line in Coconut source)
def liftA3(func: _coconut.typing.Callable[[_coconut_typevar_A_6, _coconut_typevar_B_3, _coconut_typevar_C_1], _coconut_typevar_D_0], xs: T.Any, ys: T.Any, zs: T.Any) -> T.Any:  #625 (line in Coconut source)
    """
    liftA3 :: Applicative f => (a -> b -> c -> d) -> f a -> f b -> f c -> f d
    """  #628 (line in Coconut source)
    return _coconut_tail_call_of((ap))((ap)(fmap(lambda x: lambda y: lambda z: func(x, y, z), xs), ys), zs)  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA3)  #625 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def seqAr(xs: T.Any, ys: T.Any) -> T.Any:  #632 (line in Coconut source)
    """
    seqAr :: Applicative f => f a -> f b -> f b
    seqAr = (*>)
    """  #636 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda _, y: y, xs, ys)  #637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAr)  #632 (line in Coconut source)


@_coconut_tco  #640 (line in Coconut source)
def seqAl(xs: T.Any, ys: T.Any) -> T.Any:  #640 (line in Coconut source)
    """
    seqAl :: Applicative f => f a -> f b -> f a
    seqAl = (<*)
    """  #644 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda x, _: x, xs, ys)  #645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAl)  #640 (line in Coconut source)


@_coconut_tco  #648 (line in Coconut source)
def _apply_to(x: T.Any, f: T.Any) -> T.Any:  #648 (line in Coconut source)
    return _coconut_tail_call_of(f)(x)  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_to)  #648 (line in Coconut source)


@_coconut_tco  #651 (line in Coconut source)
def apFlipped(xs: T.Any, fs: T.Any) -> T.Any:  #651 (line in Coconut source)
    """
    apFlipped :: Applicative f => f a -> f (a -> b) -> f b
    apFlipped = (<**>)
    """  #655 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(_apply_to, xs, fs)  #656 (line in Coconut source)


# Monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apFlipped)  #651 (line in Coconut source)


_coconut_typevar_F_2 = _coconut.typing.TypeVar("_coconut_typevar_F_2", infer_variance=True)  #662 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #662 (line in Coconut source)
class SupportsBind(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_2, _coconut_typevar_R_2]):  #662 (line in Coconut source)
    """Anything with a __bind__ method."""  #663 (line in Coconut source)
    def __bind__(self, func: _coconut_typevar_F_2, /) -> _coconut_typevar_R_2:  #664 (line in Coconut source)
        return bot  #664 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #664 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #664 (line in Coconut source)

def _flat_items(m: T.Any, func: T.Any) -> T.Iterator[T.Any]:  #667 (line in Coconut source)
    return (y for x in m for y in (_foldable_items)(((asTypeOf)(func(x), m))))  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat_items)  #667 (line in Coconut source)


@_coconut_tco  #671 (line in Coconut source)
def _foldable_items(xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #671 (line in Coconut source)
    if (defines)(xs, "__toList__"):  #672 (line in Coconut source)
        return _coconut_tail_call_of(method(xs, "__toList__"))()  #672 (line in Coconut source)
    return xs  #672 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldable_items)  #671 (line in Coconut source)


def _resolving(func: T.Any, m: T.Any) -> T.Any:  #675 (line in Coconut source)
    """func, with the placeholders that it returns resolved against m (a lambda is quicker to make than a composition)."""  #676 (line in Coconut source)
    return lambda x: (asTypeOf)(func(x), m)  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolving)  #675 (line in Coconut source)


if TYPE_CHECKING:  #680 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #680 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #680 (line in Coconut source)
    _coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #680 (line in Coconut source)
    _coconut_typevar_F_3 = _coconut.typing.TypeVar("_coconut_typevar_F_3", infer_variance=True)  #680 (line in Coconut source)
    @_coconut.typing.overload  #680 (line in Coconut source)
    @_coconut_tco  #680 (line in Coconut source)
    def bind(m: SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], func: _coconut_typevar_F_3) -> _coconut_typevar_R_3:  #680 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #680 (line in Coconut source)

        _coconut_case_instance_16 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #692 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_16):  #692 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Polymorphic) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #692 (line in Coconut source)
            _coconut_case_m_0 = m  #694 (line in Coconut source)
            if (defines)(_coconut_case_m_0, "__bind__"):  #694 (line in Coconut source)
                raise _coconut.NotImplementedError  #694 (line in Coconut source)
        _coconut_case_instance_17 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_17):  #698 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut_case_m_1 = _coconut_sentinel  #698 (line in Coconut source)
            return _coconut_case_m_1.__bind__(func)  #698 (line in Coconut source)
        # (the other cases resolve func's placeholders, like pure(x), against m)
        if _coconut.bool():  #700 (line in Coconut source)
            raise _coconut.NotImplementedError  #700 (line in Coconut source)
        if _coconut.bool():  #701 (line in Coconut source)
            raise _coconut.NotImplementedError  #701 (line in Coconut source)
        if _coconut.bool():  #704 (line in Coconut source)
            raise _coconut.NotImplementedError  #704 (line in Coconut source)
        if _coconut.bool():  #705 (line in Coconut source)
            raise _coconut.NotImplementedError  #705 (line in Coconut source)
        _coconut_case_instance_18 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_18):  #706 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut_case_m_2 = _coconut_sentinel  #706 (line in Coconut source)
            return _flat_items(_coconut_case_m_2, func)  #706 (line in Coconut source)
        _coconut_case_instance_19 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_19):  #707 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut_case_m_3 = _coconut_sentinel  #707 (line in Coconut source)
            return rebuild(_coconut_case_m_3, _flat_items(_coconut_case_m_3, func))  #707 (line in Coconut source)
        raise _coconut.NotImplementedError  #708 (line in Coconut source)
    @_coconut.typing.overload  #680 (line in Coconut source)
    @_coconut_tco  #680 (line in Coconut source)
    def bind(m: _coconut.typing.Sequence[_coconut_typevar_A_7], func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut.typing.Sequence[_coconut_typevar_B_4]]) -> _coconut.typing.Sequence[_coconut_typevar_B_4]:  #680 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #680 (line in Coconut source)

        _coconut_case_instance_20 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #692 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_20):  #692 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Polymorphic) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #692 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #692 (line in Coconut source)
            _coconut_case_m_0 = m  #694 (line in Coconut source)
            if (defines)(_coconut_case_m_0, "__bind__"):  #694 (line in Coconut source)
                raise _coconut.NotImplementedError  #694 (line in Coconut source)
        _coconut_case_instance_21 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_21):  #698 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut_case_m_1 = m  #698 (line in Coconut source)
            return _coconut_case_m_1.__bind__(func)  #698 (line in Coconut source)

        if _coconut.bool():  #700 (line in Coconut source)
            raise _coconut.NotImplementedError  #700 (line in Coconut source)
        if _coconut.bool():  #701 (line in Coconut source)
            raise _coconut.NotImplementedError  #701 (line in Coconut source)
        if _coconut.bool():  #704 (line in Coconut source)
            raise _coconut.NotImplementedError  #704 (line in Coconut source)
        if _coconut.bool():  #705 (line in Coconut source)
            raise _coconut.NotImplementedError  #705 (line in Coconut source)
        _coconut_case_instance_22 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_22):  #706 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut_case_m_2 = m  #706 (line in Coconut source)
            return _flat_items(_coconut_case_m_2, func)  #706 (line in Coconut source)
        _coconut_case_instance_23 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_23):  #707 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut_case_m_3 = m  #707 (line in Coconut source)
            return rebuild(_coconut_case_m_3, _flat_items(_coconut_case_m_3, func))  #707 (line in Coconut source)
        raise _coconut.NotImplementedError  #708 (line in Coconut source)
    @_coconut.typing.overload  #680 (line in Coconut source)
    @_coconut_tco  #680 (line in Coconut source)
    def bind(m: T.Tuple[_coconut_typevar_A_7, ...], func: _coconut.typing.Callable[[_coconut_typevar_A_7], T.Tuple[_coconut_typevar_B_4, ...]]) -> T.Tuple[_coconut_typevar_B_4, ...]:  #680 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #680 (line in Coconut source)

        _coconut_case_instance_24 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #692 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_24):  #692 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Polymorphic) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #692 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #692 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #692 (line in Coconut source)
            _coconut_case_m_0 = m  #694 (line in Coconut source)
            if (defines)(_coconut_case_m_0, "__bind__"):  #694 (line in Coconut source)
                raise _coconut.NotImplementedError  #694 (line in Coconut source)
        _coconut_case_instance_25 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_25):  #698 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut_case_m_1 = _coconut_sentinel  #698 (line in Coconut source)
            return _coconut_case_m_1.__bind__(func)  #698 (line in Coconut source)

        if _coconut.bool():  #700 (line in Coconut source)
            raise _coconut.NotImplementedError  #700 (line in Coconut source)
        if _coconut.bool():  #701 (line in Coconut source)
            raise _coconut.NotImplementedError  #701 (line in Coconut source)
        if _coconut.bool():  #704 (line in Coconut source)
            raise _coconut.NotImplementedError  #704 (line in Coconut source)
        if _coconut.bool():  #705 (line in Coconut source)
            raise _coconut.NotImplementedError  #705 (line in Coconut source)
        _coconut_case_instance_26 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_26):  #706 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut_case_m_2 = _coconut_sentinel  #706 (line in Coconut source)
            return _flat_items(_coconut_case_m_2, func)  #706 (line in Coconut source)
        _coconut_case_instance_27 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_27):  #707 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut_case_m_3 = _coconut_sentinel  #707 (line in Coconut source)
            return rebuild(_coconut_case_m_3, _flat_items(_coconut_case_m_3, func))  #707 (line in Coconut source)
        raise _coconut.NotImplementedError  #708 (line in Coconut source)
    @_coconut.typing.overload  #680 (line in Coconut source)
    @_coconut_tco  #680 (line in Coconut source)
    def bind(m: T.Any, func: T.Any) -> T.Any:  #680 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #680 (line in Coconut source)

        _coconut_case_item_20 = m  #692 (line in Coconut source)
        _coconut_case_instance_28 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #692 (line in Coconut source)
        if _coconut.bool():  #692 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Polymorphic) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #692 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #692 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #692 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #692 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_20, _coconut_case_instance_28)  #694 (line in Coconut source)
            _coconut_case_m_0 = _coconut_case_item_20  #694 (line in Coconut source)
            _coconut_case_func_2 = func  #694 (line in Coconut source)
            if (defines)(_coconut_case_m_0, "__bind__"):  #694 (line in Coconut source)
                raise _coconut.NotImplementedError  #694 (line in Coconut source)
        _coconut_case_instance_29 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_29):  #698 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #698 (line in Coconut source)
            _coconut_case_m_1 = _coconut_sentinel  #698 (line in Coconut source)
            return _coconut_case_m_1.__bind__(func)  #698 (line in Coconut source)

        _coconut_case_item_21 = m  #700 (line in Coconut source)
        if _coconut.bool():  #700 (line in Coconut source)
            raise _coconut.NotImplementedError  #700 (line in Coconut source)
        _coconut_case_item_22 = m  #701 (line in Coconut source)
        if _coconut.bool():  #701 (line in Coconut source)
            raise _coconut.NotImplementedError  #701 (line in Coconut source)
        _coconut_case_item_23 = m  #704 (line in Coconut source)
        if _coconut.bool():  #704 (line in Coconut source)
            raise _coconut.NotImplementedError  #704 (line in Coconut source)
        _coconut_case_item_24 = m  #705 (line in Coconut source)
        if _coconut.bool():  #705 (line in Coconut source)
            raise _coconut.NotImplementedError  #705 (line in Coconut source)
        _coconut_case_instance_30 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_30):  #706 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #706 (line in Coconut source)
            _coconut_case_m_2 = _coconut_sentinel  #706 (line in Coconut source)
            return _flat_items(_coconut_case_m_2, func)  #706 (line in Coconut source)
        _coconut_case_instance_31 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_31):  #707 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #707 (line in Coconut source)
            _coconut_case_m_3 = _coconut_sentinel  #707 (line in Coconut source)
            return rebuild(_coconut_case_m_3, _flat_items(_coconut_case_m_3, func))  #707 (line in Coconut source)
        raise _coconut.NotImplementedError  #708 (line in Coconut source)
    @_coconut_tco  #680 (line in Coconut source)
    def bind(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #680 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #680 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #680 (line in Coconut source)
else:  #680 (line in Coconut source)
    @_coconut_tco  #680 (line in Coconut source)
    @_coconut_match_params('0 m, func')  #680 (line in Coconut source)
    def bind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #680 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #680 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #680 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #680 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #680 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #680 (line in Coconut source)
        if not _coconut_match_check_6:  #692 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #692 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #692 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #692 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #692 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_55, Polymorphic):  #692 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_55  #692 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_56  #692 (line in Coconut source)
                    if not _coconut_match_kwargs:  #692 (line in Coconut source)
                        _coconut_match_check_6 = True  #692 (line in Coconut source)
            if _coconut_match_check_6:  #692 (line in Coconut source)
                m = _coconut_match_set_name_m  #692 (line in Coconut source)
                func = _coconut_match_set_name_func  #692 (line in Coconut source)
                if (defines)(m, "__bind__"):  #694 (line in Coconut source)
                    # (these resolve func's placeholders themselves, since func might return an
                    return _coconut_tail_call_of(method(m, "__bind__"))(func)  #695 (line in Coconut source)

                #  action of a monad transformer)
                else:  #694 (line in Coconut source)
                    _coconut_match_check_6 = False  #692 (line in Coconut source)

        if not _coconut_match_check_6:  #698 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #698 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #698 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #698 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #698 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_57, Generalizable):  #698 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_57  #698 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_58  #698 (line in Coconut source)
                    if not _coconut_match_kwargs:  #698 (line in Coconut source)
                        _coconut_match_check_6 = True  #698 (line in Coconut source)
            if _coconut_match_check_6:  #698 (line in Coconut source)
                m = _coconut_match_set_name_m  #698 (line in Coconut source)
                func = _coconut_match_set_name_func  #698 (line in Coconut source)

                return _coconut_tail_call_of(m.__bind__)(func)  #698 (line in Coconut source)


        if not _coconut_match_check_6:  #700 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #700 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #700 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #700 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #700 (line in Coconut source)
                if (defines)(_coconut_match_temp_59, "__bind__"):  #700 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_59  #700 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_60  #700 (line in Coconut source)
                    if not _coconut_match_kwargs:  #700 (line in Coconut source)
                        _coconut_match_check_6 = True  #700 (line in Coconut source)
            if _coconut_match_check_6:  #700 (line in Coconut source)
                m = _coconut_match_set_name_m  #700 (line in Coconut source)
                func = _coconut_match_set_name_func  #700 (line in Coconut source)

                return _coconut_tail_call_of(method(m, "__bind__"))(_resolving(func, m))  #700 (line in Coconut source)

        if not _coconut_match_check_6:  #701 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #701 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #701 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #701 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #701 (line in Coconut source)
                if (defines)(_coconut_match_temp_61, "__join__"):  #701 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_61  #701 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_62  #701 (line in Coconut source)
                    if not _coconut_match_kwargs:  #701 (line in Coconut source)
                        _coconut_match_check_6 = True  #701 (line in Coconut source)
            if _coconut_match_check_6:  #701 (line in Coconut source)
                m = _coconut_match_set_name_m  #701 (line in Coconut source)
                func = _coconut_match_set_name_func  #701 (line in Coconut source)

                return _coconut_tail_call_of(method(  #701 (line in Coconut source)
                    fmap(_resolving(func, m), m), "__join__")  #702 (line in Coconut source)
                    )()  #703 (line in Coconut source)

        if not _coconut_match_check_6:  #704 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #704 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #704 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #704 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #704 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_63):  #704 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_63  #704 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_64  #704 (line in Coconut source)
                    if not _coconut_match_kwargs:  #704 (line in Coconut source)
                        _coconut_match_check_6 = True  #704 (line in Coconut source)
            if _coconut_match_check_6:  #704 (line in Coconut source)
                m = _coconut_match_set_name_m  #704 (line in Coconut source)
                func = _coconut_match_set_name_func  #704 (line in Coconut source)

                return _coconut_tail_call_of(m.and_then)(_resolving(func, m))  #704 (line in Coconut source)

        if not _coconut_match_check_6:  #705 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #705 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #705 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #705 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #705 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_65):  #705 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_65  #705 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_66  #705 (line in Coconut source)
                    if not _coconut_match_kwargs:  #705 (line in Coconut source)
                        _coconut_match_check_6 = True  #705 (line in Coconut source)
            if _coconut_match_check_6:  #705 (line in Coconut source)
                m = _coconut_match_set_name_m  #705 (line in Coconut source)
                func = _coconut_match_set_name_func  #705 (line in Coconut source)

                return lambda r: func(m(r))(r)  #705 (line in Coconut source)

        if not _coconut_match_check_6:  #706 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #706 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #706 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #706 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #706 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_67, _Iterator):  #706 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_67  #706 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_68  #706 (line in Coconut source)
                    if not _coconut_match_kwargs:  #706 (line in Coconut source)
                        _coconut_match_check_6 = True  #706 (line in Coconut source)
            if _coconut_match_check_6:  #706 (line in Coconut source)
                m = _coconut_match_set_name_m  #706 (line in Coconut source)
                func = _coconut_match_set_name_func  #706 (line in Coconut source)

                return _coconut_tail_call_of(_flat_items)(m, func)  #706 (line in Coconut source)

        if not _coconut_match_check_6:  #707 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #707 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #707 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #707 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #707 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_69, _Iterable):  #707 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_69  #707 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_70  #707 (line in Coconut source)
                    if not _coconut_match_kwargs:  #707 (line in Coconut source)
                        _coconut_match_check_6 = True  #707 (line in Coconut source)
            if _coconut_match_check_6:  #707 (line in Coconut source)
                m = _coconut_match_set_name_m  #707 (line in Coconut source)
                func = _coconut_match_set_name_func  #707 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(m, _flat_items(m, func))  #707 (line in Coconut source)

        if not _coconut_match_check_6:  #708 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #708 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #708 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #708 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #708 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_71  #708 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_72  #708 (line in Coconut source)
                if not _coconut_match_kwargs:  #708 (line in Coconut source)
                    _coconut_match_check_6 = True  #708 (line in Coconut source)
            if _coconut_match_check_6:  #708 (line in Coconut source)
                m = _coconut_match_set_name_m  #708 (line in Coconut source)
                func = _coconut_match_set_name_func  #708 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Monad", m)  #708 (line in Coconut source)



        if _coconut_match_check_6 is False:  #680 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bind[A, B, R, F]', _coconut_match_args, _coconut_match_kwargs)  #680 (line in Coconut source)




@_coconut_tco  #711 (line in Coconut source)
def bindFrom(func: T.Any, m: T.Any) -> T.Any:  #711 (line in Coconut source)
    """
    bindFrom :: Monad m => (a -> m b) -> m a -> m b
    bindFrom = (=<<)
    """  #715 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, func)  #716 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindFrom)  #711 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #719 (line in Coconut source)

@_coconut_tco  #723 (line in Coconut source)
def seqM(m1: T.Any, m2: _coconut_typevar_M_0) -> _coconut_typevar_M_0:  #719 (line in Coconut source)
    """
    seqM :: Monad m => m a -> m b -> m b
    seqM = (>>)
    """  #723 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda _: m2))  #724 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqM)  #719 (line in Coconut source)


@_coconut_tco  #727 (line in Coconut source)
def join(mm: T.Any) -> T.Any:  #727 (line in Coconut source)
    """
    join :: Monad m => m (m a) -> m a
    -- join is overridden by the __join__ method, if there is one,
    --  and is otherwise bind(mm, id)
    """  #732 (line in Coconut source)
    if (defines)(mm, "__join__") and not (defines)(mm, "__bind__"):  #735 (line in Coconut source)
        return _coconut_tail_call_of(method(mm, "__join__"))()  #734 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mm, ident)  #736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #727 (line in Coconut source)


def kleisli(f: T.Any, g: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #740 (line in Coconut source)
    """
    kleisli :: Monad m => (a -> m b) -> (b -> m c) -> a -> m c
    kleisli = (>=>)
    """  #744 (line in Coconut source)
    return lambda *args, **kwargs: (bind)(f(*args, **kwargs), g)  #745 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisli)  #740 (line in Coconut source)


@_coconut_tco  #748 (line in Coconut source)
def kleisliFrom(g: T.Any, f: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #748 (line in Coconut source)
    """
    kleisliFrom :: Monad m => (b -> m c) -> (a -> m b) -> a -> m c
    kleisliFrom = (<=<)
    """  #752 (line in Coconut source)
    return _coconut_tail_call_of(kleisli)(f, g)  #753 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisliFrom)  #748 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #756 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #756 (line in Coconut source)

@_coconut_tco  #759 (line in Coconut source)
def liftM(func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_B_5], m: T.Any) -> T.Any:  #756 (line in Coconut source)
    """
    liftM :: Monad m => (a1 -> r) -> m a1 -> m r
    """  #759 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda x: pure(func(x))))  #760 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM)  #756 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #763 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #763 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #763 (line in Coconut source)

@_coconut_tco  #766 (line in Coconut source)
def liftM2(func: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_B_6], _coconut_typevar_C_2], m1: T.Any, m2: T.Any) -> T.Any:  #763 (line in Coconut source)
    """
    liftM2 :: Monad m => (a1 -> a2 -> r) -> m a1 -> m a2 -> m r
    """  #766 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda x: (bind)(m2, (lambda y: pure(func(x, y))))))  #767 (line in Coconut source)


# Semigroup and Monoid:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM2)  #763 (line in Coconut source)


if TYPE_CHECKING:  #773 (line in Coconut source)
    @_coconut_tco  #773 (line in Coconut source)
    def _mappend(x: T.Any, y: T.Any) -> T.Any:  #773 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #773 (line in Coconut source)

        _coconut_case_x_2 = x  #776 (line in Coconut source)
        _coconut_case_y_0 = y  #776 (line in Coconut source)
        if (defines)(_coconut_case_x_2, "__mappend__"):  #776 (line in Coconut source)
            return method(_coconut_case_x_2, "__mappend__")(_coconut_case_y_0)  #776 (line in Coconut source)
        _coconut_case_instance_32 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #777 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_32):  #777 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #777 (line in Coconut source)
            return ByType("mappend", lambda example: mappend((asTypeOf)(_coconut_case_x_3, example), (asTypeOf)(y, example)))  #778 (line in Coconut source)
        if x is None:  #779 (line in Coconut source)
            return None  #779 (line in Coconut source)
        _coconut_case_item_25 = x  #780 (line in Coconut source)
        if _coconut.bool():  #780 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #780 (line in Coconut source)
            _coconut_case_y_1 = y  #780 (line in Coconut source)
            if len(_coconut_case_x_4) == len(_coconut_case_y_1):  #780 (line in Coconut source)
                return tuple(  #780 (line in Coconut source)
                    (mappend(a, b) for a, b in zip(_coconut_case_x_4, _coconut_case_y_1)))  #781 (line in Coconut source)
        _coconut_case_item_26 = x  #783 (line in Coconut source)
        if _coconut.bool():  #783 (line in Coconut source)
            raise TypeError("mappend: tuples must have the same length")  #784 (line in Coconut source)
        _coconut_case_item_27 = x  #785 (line in Coconut source)
        if _coconut.bool():  #785 (line in Coconut source)
            raise TypeError(  #786 (line in Coconut source)
                "numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #787 (line in Coconut source)
        _coconut_case_item_28 = x  #789 (line in Coconut source)
        if _coconut.bool():  #789 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #789 (line in Coconut source)
            return _coconut_case_x_5 + y  #789 (line in Coconut source)
        _coconut_case_item_29 = x  #790 (line in Coconut source)
        if _coconut.bool():  #790 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #790 (line in Coconut source)
            return _coconut_case_x_6 | y  #790 (line in Coconut source)
        _coconut_case_instance_33 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #791 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_33):  #791 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #791 (line in Coconut source)
            return rebuild(_coconut_case_x_7, (flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: y.items(), lambda: _coconut_case_x_7.items()))))  #791 (line in Coconut source)
        _coconut_case_item_30 = x  #792 (line in Coconut source)
        if _coconut.bool():  #792 (line in Coconut source)
            f = _coconut_sentinel  #792 (line in Coconut source)
            g = y  #792 (line in Coconut source)
            return lambda *args, **kwargs: mappend(  #792 (line in Coconut source)
                f(*args, **kwargs), g(*args, **kwargs))  #793 (line in Coconut source)
        _coconut_case_instance_34 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #795 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_34):  #795 (line in Coconut source)
            _coconut_case_x_8 = _coconut_sentinel  #795 (line in Coconut source)
            return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_case_x_8), _coconut_eager_thunk(lambda: y))))  #795 (line in Coconut source)
        # (only a data type with any number of fields, data Xs(*xs), is a list of them)
        _coconut_case_item_31 = x  #797 (line in Coconut source)
        if _coconut.bool():  #798 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #797 (line in Coconut source)
            return (safe_call(  #798 (line in Coconut source)
                _coconut_implicit_lambda(lambda _=None:  #800 (line in Coconut source)
                rebuild(_coconut_case_x_9, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_case_x_9), _coconut_eager_thunk(lambda: y)))))))  #798 (line in Coconut source)
                .expect_error(TypeError)  #799 (line in Coconut source)
                .result_or_else(lambda _: noInstance("Semigroup", _coconut_case_x_9)))  #800 (line in Coconut source)
        _coconut_case_instance_35 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #802 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_35):  #802 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #802 (line in Coconut source)
            return rebuild(_coconut_case_x_10, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_case_x_10), _coconut_eager_thunk(lambda: y)))))  #802 (line in Coconut source)
        _coconut_case_x_11 = _coconut_sentinel  #803 (line in Coconut source)
        return noInstance("Semigroup", _coconut_case_x_11)  #803 (line in Coconut source)


else:  #773 (line in Coconut source)
    @_coconut_tco  #773 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #773 (line in Coconut source)
    def _mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #773 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #773 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #773 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #773 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #773 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #773 (line in Coconut source)
        if not _coconut_match_check_7:  #776 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #776 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #776 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #776 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #776 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_73  #776 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_74  #776 (line in Coconut source)
                if not _coconut_match_kwargs:  #776 (line in Coconut source)
                    _coconut_match_check_7 = True  #776 (line in Coconut source)
            if _coconut_match_check_7:  #776 (line in Coconut source)
                x = _coconut_match_set_name_x  #776 (line in Coconut source)
                y = _coconut_match_set_name_y  #776 (line in Coconut source)
                if (defines)(x, "__mappend__"):  #776 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__mappend__"))(y)  #776 (line in Coconut source)
                else:  #776 (line in Coconut source)
                    _coconut_match_check_7 = False  #776 (line in Coconut source)

        if not _coconut_match_check_7:  #777 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #777 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #777 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #777 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #777 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_75, Polymorphic):  #777 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_75  #777 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_76  #777 (line in Coconut source)
                    if not _coconut_match_kwargs:  #777 (line in Coconut source)
                        _coconut_match_check_7 = True  #777 (line in Coconut source)
            if _coconut_match_check_7:  #777 (line in Coconut source)
                x = _coconut_match_set_name_x  #777 (line in Coconut source)
                y = _coconut_match_set_name_y  #777 (line in Coconut source)

                return ByType("mappend", lambda example: mappend((asTypeOf)(x, example), (asTypeOf)(y, example)))  #778 (line in Coconut source)

        if not _coconut_match_check_7:  #779 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #779 (line in Coconut source)
            if _coconut_match_args_len == 2:  #779 (line in Coconut source)
                if _coconut_match_args[0] is None:  #779 (line in Coconut source)
                    if not _coconut_match_kwargs:  #779 (line in Coconut source)
                        _coconut_match_check_7 = True  #779 (line in Coconut source)
            if _coconut_match_check_7:  #779 (line in Coconut source)

                return None  #779 (line in Coconut source)

        if not _coconut_match_check_7:  #780 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #780 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #780 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #780 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #780 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_77):  #780 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_77  #780 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_78  #780 (line in Coconut source)
                    if not _coconut_match_kwargs:  #780 (line in Coconut source)
                        _coconut_match_check_7 = True  #780 (line in Coconut source)
            if _coconut_match_check_7:  #780 (line in Coconut source)
                x = _coconut_match_set_name_x  #780 (line in Coconut source)
                y = _coconut_match_set_name_y  #780 (line in Coconut source)
                if len(x) == len(y):  #780 (line in Coconut source)

                    return tuple(  #780 (line in Coconut source)
                        (mappend(a, b) for a, b in zip(x, y)))  #781 (line in Coconut source)
                else:  #780 (line in Coconut source)
                    _coconut_match_check_7 = False  #780 (line in Coconut source)

        if not _coconut_match_check_7:  #783 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #783 (line in Coconut source)
            if _coconut_match_args_len == 2:  #783 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_args[0]):  #783 (line in Coconut source)
                    if not _coconut_match_kwargs:  #783 (line in Coconut source)
                        _coconut_match_check_7 = True  #783 (line in Coconut source)
            if _coconut_match_check_7:  #783 (line in Coconut source)

                raise TypeError("mappend: tuples must have the same length")  #784 (line in Coconut source)

        if not _coconut_match_check_7:  #785 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #785 (line in Coconut source)
            if _coconut_match_args_len == 2:  #785 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (bool, int, float, complex)):  #785 (line in Coconut source)
                    if not _coconut_match_kwargs:  #785 (line in Coconut source)
                        _coconut_match_check_7 = True  #785 (line in Coconut source)
            if _coconut_match_check_7:  #785 (line in Coconut source)

                raise TypeError(  #786 (line in Coconut source)
                    "numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #787 (line in Coconut source)

        if not _coconut_match_check_7:  #789 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #789 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #789 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #789 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #789 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_79, (str, bytes, list)):  #789 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_79  #789 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_80  #789 (line in Coconut source)
                    if not _coconut_match_kwargs:  #789 (line in Coconut source)
                        _coconut_match_check_7 = True  #789 (line in Coconut source)
            if _coconut_match_check_7:  #789 (line in Coconut source)
                x = _coconut_match_set_name_x  #789 (line in Coconut source)
                y = _coconut_match_set_name_y  #789 (line in Coconut source)

                return x + y  #789 (line in Coconut source)

        if not _coconut_match_check_7:  #790 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #790 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #790 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #790 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #790 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_81, (set, frozenset)):  #790 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_81  #790 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_82  #790 (line in Coconut source)
                    if not _coconut_match_kwargs:  #790 (line in Coconut source)
                        _coconut_match_check_7 = True  #790 (line in Coconut source)
            if _coconut_match_check_7:  #790 (line in Coconut source)
                x = _coconut_match_set_name_x  #790 (line in Coconut source)
                y = _coconut_match_set_name_y  #790 (line in Coconut source)

                return x | y  #790 (line in Coconut source)

        if not _coconut_match_check_7:  #791 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #791 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #791 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #791 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #791 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_83, _Mapping):  #791 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_83  #791 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_84  #791 (line in Coconut source)
                    if not _coconut_match_kwargs:  #791 (line in Coconut source)
                        _coconut_match_check_7 = True  #791 (line in Coconut source)
            if _coconut_match_check_7:  #791 (line in Coconut source)
                x = _coconut_match_set_name_x  #791 (line in Coconut source)
                y = _coconut_match_set_name_y  #791 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, (flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: y.items(), lambda: x.items()))))  #791 (line in Coconut source)

        if not _coconut_match_check_7:  #792 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #792 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #792 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #792 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #792 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_85):  #792 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_85  #792 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_86  #792 (line in Coconut source)
                    if not _coconut_match_kwargs:  #792 (line in Coconut source)
                        _coconut_match_check_7 = True  #792 (line in Coconut source)
            if _coconut_match_check_7:  #792 (line in Coconut source)
                f = _coconut_match_set_name_f  #792 (line in Coconut source)
                g = _coconut_match_set_name_g  #792 (line in Coconut source)

                return lambda *args, **kwargs: mappend(  #792 (line in Coconut source)
                    f(*args, **kwargs), g(*args, **kwargs))  #793 (line in Coconut source)

        if not _coconut_match_check_7:  #795 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #795 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #795 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #795 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #795 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_87, _Iterator):  #795 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_87  #795 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_88  #795 (line in Coconut source)
                    if not _coconut_match_kwargs:  #795 (line in Coconut source)
                        _coconut_match_check_7 = True  #795 (line in Coconut source)
            if _coconut_match_check_7:  #795 (line in Coconut source)
                x = _coconut_match_set_name_x  #795 (line in Coconut source)
                y = _coconut_match_set_name_y  #795 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #795 (line in Coconut source)


        if not _coconut_match_check_7:  #797 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #797 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #797 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #797 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #797 (line in Coconut source)
                if (_is_data)(_coconut_match_temp_89):  #797 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_89  #797 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_90  #797 (line in Coconut source)
                    if not _coconut_match_kwargs:  #797 (line in Coconut source)
                        _coconut_match_check_7 = True  #797 (line in Coconut source)
            if _coconut_match_check_7:  #797 (line in Coconut source)
                x = _coconut_match_set_name_x  #797 (line in Coconut source)
                y = _coconut_match_set_name_y  #797 (line in Coconut source)

                return _coconut_tail_call_of(safe_call(  #798 (line in Coconut source)
                    _coconut_implicit_lambda(lambda _=None:  #800 (line in Coconut source)
                    rebuild(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))))  #798 (line in Coconut source)
                    .expect_error(TypeError)  #799 (line in Coconut source)
                    .result_or_else)(lambda _: noInstance("Semigroup", x))  #800 (line in Coconut source)

        if not _coconut_match_check_7:  #802 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #802 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #802 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #802 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #802 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_91, _Iterable):  #802 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_91  #802 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_92  #802 (line in Coconut source)
                    if not _coconut_match_kwargs:  #802 (line in Coconut source)
                        _coconut_match_check_7 = True  #802 (line in Coconut source)
            if _coconut_match_check_7:  #802 (line in Coconut source)
                x = _coconut_match_set_name_x  #802 (line in Coconut source)
                y = _coconut_match_set_name_y  #802 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #802 (line in Coconut source)

        if not _coconut_match_check_7:  #803 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #803 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #803 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #803 (line in Coconut source)
                if not _coconut_match_kwargs:  #803 (line in Coconut source)
                    _coconut_match_check_7 = True  #803 (line in Coconut source)
            if _coconut_match_check_7:  #803 (line in Coconut source)
                x = _coconut_match_set_name_x  #803 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Semigroup", x)  #803 (line in Coconut source)



        if _coconut_match_check_7 is False:  #773 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mappend', _coconut_match_args, _coconut_match_kwargs)  #773 (line in Coconut source)




if TYPE_CHECKING:  #806 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #806 (line in Coconut source)
    def mappend(x: _coconut_typevar_A_10, y: _coconut_typevar_A_10) -> _coconut_typevar_A_10:  #806 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #806 (line in Coconut source)

        if _coconut.isinstance(x, Mempty):  #816 (line in Coconut source)
            return y  #816 (line in Coconut source)
        if _coconut.isinstance(y, Mempty):  #817 (line in Coconut source)
            return x  #817 (line in Coconut source)
        return (lambda rx: _mappend(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #818 (line in Coconut source)


else:  #806 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #806 (line in Coconut source)
    def mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #806 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #806 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #806 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #806 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #806 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #806 (line in Coconut source)
        if not _coconut_match_check_8:  #816 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #816 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #816 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0]  #816 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #816 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_93, Mempty):  #816 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_data_fields(_coconut_match_temp_93, Mempty, 'Mempty', 0)  #816 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_94  #816 (line in Coconut source)
                    if _coconut_match_temp_95 is not None:  #816 (line in Coconut source)
                        if not _coconut_match_kwargs:  #816 (line in Coconut source)
                            _coconut_match_check_8 = True  #816 (line in Coconut source)
            if _coconut_match_check_8:  #816 (line in Coconut source)
                y = _coconut_match_set_name_y  #816 (line in Coconut source)

                return y  #816 (line in Coconut source)

        if not _coconut_match_check_8:  #817 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #817 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #817 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #817 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1]  #817 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_96, Mempty):  #817 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_data_fields(_coconut_match_temp_96, Mempty, 'Mempty', 0)  #817 (line in Coconut source)
                    if _coconut_match_temp_97 is not None:  #817 (line in Coconut source)
                        if not _coconut_match_kwargs:  #817 (line in Coconut source)
                            _coconut_match_check_8 = True  #817 (line in Coconut source)
            if _coconut_match_check_8:  #817 (line in Coconut source)
                x = _coconut_match_set_name_x  #817 (line in Coconut source)

                return x  #817 (line in Coconut source)

        if not _coconut_match_check_8:  #818 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #818 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #818 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #818 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #818 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_98  #818 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_99  #818 (line in Coconut source)
                if not _coconut_match_kwargs:  #818 (line in Coconut source)
                    _coconut_match_check_8 = True  #818 (line in Coconut source)
            if _coconut_match_check_8:  #818 (line in Coconut source)
                x = _coconut_match_set_name_x  #818 (line in Coconut source)
                y = _coconut_match_set_name_y  #818 (line in Coconut source)

                return (lambda rx: _mappend(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #818 (line in Coconut source)



        if _coconut_match_check_8 is False:  #806 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mappend[A]', _coconut_match_args, _coconut_match_kwargs)  #806 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #821 (line in Coconut source)

def mconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #821 (line in Coconut source)
    """
    mconcat :: Monoid a => [a] -> a
    """  #824 (line in Coconut source)
    return (reduce)(lambda acc, x: mappend(x, acc), reversed(tuple(xs)), mempty)  #825 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #821 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #828 (line in Coconut source)

def sconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> _coconut_typevar_A_12:  #828 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #831 (line in Coconut source)
    return reduce(mappend, xs)  #832 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #828 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #835 (line in Coconut source)

@_coconut_tco  #840 (line in Coconut source)
def stimes(n: int, x: _coconut_typevar_A_13) -> _coconut_typevar_A_13:  #835 (line in Coconut source)
    """
    stimes :: (Integral b, Semigroup a) => b -> a -> a
    -- overridden by the __stimes__ method, for types where any n makes sense (such as groups)
    --  or that have a faster way
    """  #840 (line in Coconut source)
    if (defines)(x, "__stimes__"):  #841 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__stimes__"))(n)  #842 (line in Coconut source)
    if n <= 0:  #843 (line in Coconut source)
        raise ValueError("stimes: positive multiplier expected")  #844 (line in Coconut source)
    return _coconut_tail_call_of((sconcat))((x,) * n)  #845 (line in Coconut source)


# Alternative and MonadPlus:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimes)  #835 (line in Coconut source)


if TYPE_CHECKING:  #851 (line in Coconut source)
    @_coconut_tco  #851 (line in Coconut source)
    def _alt(x: T.Any, y: T.Any) -> T.Any:  #851 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #851 (line in Coconut source)

        _coconut_case_x_12 = x  #854 (line in Coconut source)
        _coconut_case_y_2 = y  #854 (line in Coconut source)
        if (defines)(_coconut_case_x_12, "__alt__"):  #854 (line in Coconut source)
            return method(_coconut_case_x_12, "__alt__")(_coconut_case_y_2)  #854 (line in Coconut source)
        _coconut_case_item_32 = x  #855 (line in Coconut source)
        if _coconut.bool():  #855 (line in Coconut source)
            return y  #855 (line in Coconut source)
        # a monad transformer that has no instance of its own uses the inner monad's
        _coconut_case_x_13 = _coconut_sentinel  #857 (line in Coconut source)
        _coconut_case_y_3 = y  #857 (line in Coconut source)
        if (defines)(_coconut_case_x_13, "__controlT__"):  #857 (line in Coconut source)
            return method(_coconut_case_x_13, "__controlT__")(  #857 (line in Coconut source)
                lambda run: (alt)(run(_coconut_case_x_13), run(_coconut_case_y_3)))  #858 (line in Coconut source)
        _coconut_case_instance_36 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #860 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_36):  #860 (line in Coconut source)
            _coconut_case_x_14 = _coconut_sentinel  #860 (line in Coconut source)
            return ByType(  #860 (line in Coconut source)
                "<|>", lambda example: alt((asTypeOf)(_coconut_case_x_14, example), (asTypeOf)(y, example)))  #861 (line in Coconut source)
        _coconut_case_item_33 = x  #863 (line in Coconut source)
        if _coconut.bool():  #863 (line in Coconut source)
            _coconut_case_x_15 = _coconut_sentinel  #863 (line in Coconut source)
            return _coconut_case_x_15 + y  #863 (line in Coconut source)
        _coconut_case_instance_37 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #864 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_37):  #864 (line in Coconut source)
            _coconut_case_x_16 = _coconut_sentinel  #864 (line in Coconut source)
            return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_case_x_16), _coconut_eager_thunk(lambda: y))))  #864 (line in Coconut source)
        _coconut_case_instance_38 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #865 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_38):  #865 (line in Coconut source)
            _coconut_case_x_17 = _coconut_sentinel  #865 (line in Coconut source)
            return rebuild(_coconut_case_x_17, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_case_x_17), _coconut_eager_thunk(lambda: y)))))  #865 (line in Coconut source)
        _coconut_case_x_18 = _coconut_sentinel  #866 (line in Coconut source)
        return noInstance("Alternative", _coconut_case_x_18)  #866 (line in Coconut source)


else:  #851 (line in Coconut source)
    @_coconut_tco  #851 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #851 (line in Coconut source)
    def _alt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #851 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #851 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #851 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #851 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #851 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #851 (line in Coconut source)
        if not _coconut_match_check_9:  #854 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #854 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #854 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #854 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #854 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_100  #854 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_101  #854 (line in Coconut source)
                if not _coconut_match_kwargs:  #854 (line in Coconut source)
                    _coconut_match_check_9 = True  #854 (line in Coconut source)
            if _coconut_match_check_9:  #854 (line in Coconut source)
                x = _coconut_match_set_name_x  #854 (line in Coconut source)
                y = _coconut_match_set_name_y  #854 (line in Coconut source)
                if (defines)(x, "__alt__"):  #854 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__alt__"))(y)  #854 (line in Coconut source)
                else:  #854 (line in Coconut source)
                    _coconut_match_check_9 = False  #854 (line in Coconut source)

        if not _coconut_match_check_9:  #855 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #855 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #855 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (Fail, Empty)):  #855 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #855 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_102  #855 (line in Coconut source)
                    if not _coconut_match_kwargs:  #855 (line in Coconut source)
                        _coconut_match_check_9 = True  #855 (line in Coconut source)
            if _coconut_match_check_9:  #855 (line in Coconut source)
                y = _coconut_match_set_name_y  #855 (line in Coconut source)

                return y  #855 (line in Coconut source)


        if not _coconut_match_check_9:  #857 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #857 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #857 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #857 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #857 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_103  #857 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_104  #857 (line in Coconut source)
                if not _coconut_match_kwargs:  #857 (line in Coconut source)
                    _coconut_match_check_9 = True  #857 (line in Coconut source)
            if _coconut_match_check_9:  #857 (line in Coconut source)
                x = _coconut_match_set_name_x  #857 (line in Coconut source)
                y = _coconut_match_set_name_y  #857 (line in Coconut source)
                if (defines)(x, "__controlT__"):  #857 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__controlT__"))(  #857 (line in Coconut source)
                        lambda run: (alt)(run(x), run(y)))  #858 (line in Coconut source)
                else:  #857 (line in Coconut source)
                    _coconut_match_check_9 = False  #857 (line in Coconut source)

        if not _coconut_match_check_9:  #860 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #860 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #860 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #860 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #860 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_105, Polymorphic):  #860 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_105  #860 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_106  #860 (line in Coconut source)
                    if not _coconut_match_kwargs:  #860 (line in Coconut source)
                        _coconut_match_check_9 = True  #860 (line in Coconut source)
            if _coconut_match_check_9:  #860 (line in Coconut source)
                x = _coconut_match_set_name_x  #860 (line in Coconut source)
                y = _coconut_match_set_name_y  #860 (line in Coconut source)

                return ByType(  #860 (line in Coconut source)
                    "<|>", lambda example: alt((asTypeOf)(x, example), (asTypeOf)(y, example)))  #861 (line in Coconut source)

        if not _coconut_match_check_9:  #863 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #863 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #863 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #863 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #863 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_107, (str, bytes, list, tuple)):  #863 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_107  #863 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_108  #863 (line in Coconut source)
                    if not _coconut_match_kwargs:  #863 (line in Coconut source)
                        _coconut_match_check_9 = True  #863 (line in Coconut source)
            if _coconut_match_check_9:  #863 (line in Coconut source)
                x = _coconut_match_set_name_x  #863 (line in Coconut source)
                y = _coconut_match_set_name_y  #863 (line in Coconut source)

                return x + y  #863 (line in Coconut source)

        if not _coconut_match_check_9:  #864 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #864 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #864 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #864 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #864 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_109, _Iterator):  #864 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_109  #864 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_110  #864 (line in Coconut source)
                    if not _coconut_match_kwargs:  #864 (line in Coconut source)
                        _coconut_match_check_9 = True  #864 (line in Coconut source)
            if _coconut_match_check_9:  #864 (line in Coconut source)
                x = _coconut_match_set_name_x  #864 (line in Coconut source)
                y = _coconut_match_set_name_y  #864 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #864 (line in Coconut source)

        if not _coconut_match_check_9:  #865 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #865 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #865 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #865 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #865 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_111, _Iterable):  #865 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_111  #865 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_112  #865 (line in Coconut source)
                    if not _coconut_match_kwargs:  #865 (line in Coconut source)
                        _coconut_match_check_9 = True  #865 (line in Coconut source)
            if _coconut_match_check_9:  #865 (line in Coconut source)
                x = _coconut_match_set_name_x  #865 (line in Coconut source)
                y = _coconut_match_set_name_y  #865 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #865 (line in Coconut source)

        if not _coconut_match_check_9:  #866 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #866 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #866 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #866 (line in Coconut source)
                if not _coconut_match_kwargs:  #866 (line in Coconut source)
                    _coconut_match_check_9 = True  #866 (line in Coconut source)
            if _coconut_match_check_9:  #866 (line in Coconut source)
                x = _coconut_match_set_name_x  #866 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Alternative", x)  #866 (line in Coconut source)



        if _coconut_match_check_9 is False:  #851 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alt', _coconut_match_args, _coconut_match_kwargs)  #851 (line in Coconut source)




if TYPE_CHECKING:  #869 (line in Coconut source)
    @_coconut_tco  #869 (line in Coconut source)
    def alt(x: T.Any, y: T.Any) -> T.Any:  #869 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #869 (line in Coconut source)

        if _coconut.isinstance(x, Empty):  #877 (line in Coconut source)
            return y  #877 (line in Coconut source)
        if _coconut.isinstance(y, Empty):  #878 (line in Coconut source)
            return x  #878 (line in Coconut source)
        _coconut_case_item_34 = x  #879 (line in Coconut source)
        _coconut_case_instance_39 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #879 (line in Coconut source)
        if _coconut.bool():  #881 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_34, _coconut_case_instance_39)  #881 (line in Coconut source)
            _coconut_case_x_19 = _coconut_case_item_34  #881 (line in Coconut source)
            _coconut_case_y_4 = y  #881 (line in Coconut source)
            if (defines)(_coconut_case_x_19, "__alt__"):  #881 (line in Coconut source)
                return method(_coconut_case_x_19, "__alt__")(_coconut_case_y_4)  #882 (line in Coconut source)
        _coconut_case_instance_40 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #883 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_40):  #883 (line in Coconut source)
            _coconut_case_x_20 = _coconut_sentinel  #883 (line in Coconut source)
            return (alt)(_coconut_case_x_20.generalize(), y)  #883 (line in Coconut source)
        _coconut_case_item_35 = x  #884 (line in Coconut source)
        _coconut_case_instance_41 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #884 (line in Coconut source)
        _coconut_case_item_36 = y  #884 (line in Coconut source)
        _coconut_case_instance_42 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #884 (line in Coconut source)
        if _coconut.bool():  #887 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_35, _coconut_case_instance_41)  #887 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_36, _coconut_case_instance_42)  #887 (line in Coconut source)
            _coconut_case_x_21 = _coconut_case_item_35  #887 (line in Coconut source)
            _coconut_case_y_5 = _coconut_case_item_36  #887 (line in Coconut source)
            if not ((defines)(_coconut_case_y_5, "__alt__") and (isinstance)(_coconut_case_x_21, (Pure, Fail))):  #887 (line in Coconut source)
                return (alt)(_coconut_case_x_21, _coconut_case_y_5.generalize())  #888 (line in Coconut source)
        _coconut_case_x_22 = _coconut_case_y_6 = _coconut_sentinel  #889 (line in Coconut source)
        return (lambda rx: _alt(rx, (asTypeOf)(_coconut_case_y_6, rx)))(((asTypeOf)(_coconut_case_x_22, _coconut_case_y_6)))  #889 (line in Coconut source)


else:  #869 (line in Coconut source)
    @_coconut_tco  #869 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #869 (line in Coconut source)
    def alt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #869 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #869 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #869 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #869 (line in Coconut source)
        while True:  #869 (line in Coconut source)

            _coconut_match_check_10 = False  # type: _coconut.bool  #869 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #869 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #869 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #869 (line in Coconut source)
            if not _coconut_match_check_10:  #877 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #877 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #877 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[0]  #877 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #877 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_113, Empty):  #877 (line in Coconut source)
                        _coconut_match_temp_115 = _coconut_match_data_fields(_coconut_match_temp_113, Empty, 'Empty', 0)  #877 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_114  #877 (line in Coconut source)
                        if _coconut_match_temp_115 is not None:  #877 (line in Coconut source)
                            if not _coconut_match_kwargs:  #877 (line in Coconut source)
                                _coconut_match_check_10 = True  #877 (line in Coconut source)
                if _coconut_match_check_10:  #877 (line in Coconut source)
                    y = _coconut_match_set_name_y  #877 (line in Coconut source)

                    return y  #877 (line in Coconut source)

            if not _coconut_match_check_10:  #878 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #878 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #878 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #878 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_args[1]  #878 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_116, Empty):  #878 (line in Coconut source)
                        _coconut_match_temp_117 = _coconut_match_data_fields(_coconut_match_temp_116, Empty, 'Empty', 0)  #878 (line in Coconut source)
                        if _coconut_match_temp_117 is not None:  #878 (line in Coconut source)
                            if not _coconut_match_kwargs:  #878 (line in Coconut source)
                                _coconut_match_check_10 = True  #878 (line in Coconut source)
                if _coconut_match_check_10:  #878 (line in Coconut source)
                    x = _coconut_match_set_name_x  #878 (line in Coconut source)

                    return x  #878 (line in Coconut source)

            if not _coconut_match_check_10:  #879 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #879 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #879 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #879 (line in Coconut source)
                    _coconut_match_temp_119 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #879 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_118, Generalizable):  #879 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_118  #879 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_119  #879 (line in Coconut source)
                        if not _coconut_match_kwargs:  #879 (line in Coconut source)
                            _coconut_match_check_10 = True  #879 (line in Coconut source)
                if _coconut_match_check_10:  #879 (line in Coconut source)
                    x = _coconut_match_set_name_x  #879 (line in Coconut source)
                    y = _coconut_match_set_name_y  #879 (line in Coconut source)
                    if (defines)(x, "__alt__"):  #881 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__alt__"))(y)  #882 (line in Coconut source)
                    else:  #881 (line in Coconut source)
                        _coconut_match_check_10 = False  #879 (line in Coconut source)

            if not _coconut_match_check_10:  #883 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #883 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #883 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #883 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #883 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_120, Generalizable):  #883 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_120  #883 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_121  #883 (line in Coconut source)
                        if not _coconut_match_kwargs:  #883 (line in Coconut source)
                            _coconut_match_check_10 = True  #883 (line in Coconut source)
                if _coconut_match_check_10:  #883 (line in Coconut source)
                    x = _coconut_match_set_name_x  #883 (line in Coconut source)
                    y = _coconut_match_set_name_y  #883 (line in Coconut source)

                    try:  #883 (line in Coconut source)
                        _coconut_tre_check_0 = alt is _coconut_recursive_func_1  #883 (line in Coconut source)
                    except _coconut.NameError:  #883 (line in Coconut source)
                        _coconut_tre_check_0 = False  #883 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #883 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.generalize(), y)  #883 (line in Coconut source)
                        continue  #883 (line in Coconut source)
                    else:  #883 (line in Coconut source)
                        return _coconut_tail_call_of(alt)(x.generalize(), y)  #883 (line in Coconut source)


            if not _coconut_match_check_10:  #884 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #884 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #884 (line in Coconut source)
                    _coconut_match_temp_122 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #884 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #884 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_122, Polymorphic):  #884 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_122  #884 (line in Coconut source)
                        if (isinstance)(_coconut_match_temp_123, Generalizable):  #884 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_123  #884 (line in Coconut source)
                            if not _coconut_match_kwargs:  #884 (line in Coconut source)
                                _coconut_match_check_10 = True  #884 (line in Coconut source)
                if _coconut_match_check_10:  #884 (line in Coconut source)
                    x = _coconut_match_set_name_x  #884 (line in Coconut source)
                    y = _coconut_match_set_name_y  #884 (line in Coconut source)
                    if not ((defines)(y, "__alt__") and (isinstance)(x, (Pure, Fail))):  #887 (line in Coconut source)

                        try:  #888 (line in Coconut source)
                            _coconut_tre_check_0 = alt is _coconut_recursive_func_1  #888 (line in Coconut source)
                        except _coconut.NameError:  #888 (line in Coconut source)
                            _coconut_tre_check_0 = False  #888 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #888 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x,  #884 (line in Coconut source)
                                y.generalize())  #888 (line in Coconut source)
                            continue  #884 (line in Coconut source)
                        else:  #888 (line in Coconut source)
                            return _coconut_tail_call_of(alt)(x, y.generalize())  #888 (line in Coconut source)

                    else:  #887 (line in Coconut source)
                        _coconut_match_check_10 = False  #884 (line in Coconut source)

            if not _coconut_match_check_10:  #889 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #889 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #889 (line in Coconut source)
                    _coconut_match_temp_124 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #889 (line in Coconut source)
                    _coconut_match_temp_125 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #889 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_124  #889 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_125  #889 (line in Coconut source)
                    if not _coconut_match_kwargs:  #889 (line in Coconut source)
                        _coconut_match_check_10 = True  #889 (line in Coconut source)
                if _coconut_match_check_10:  #889 (line in Coconut source)
                    x = _coconut_match_set_name_x  #889 (line in Coconut source)
                    y = _coconut_match_set_name_y  #889 (line in Coconut source)

                    return (lambda rx: _alt(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #889 (line in Coconut source)



            if _coconut_match_check_10 is False:  #869 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def alt', _coconut_match_args, _coconut_match_kwargs)  #869 (line in Coconut source)
            return None  #869 (line in Coconut source)

    _coconut_recursive_func_1 = alt  #869 (line in Coconut source)



mplus = alt  #892 (line in Coconut source)

#: mzero :: MonadPlus m => m a
mzero: T.Any = empty  #895 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #895 (line in Coconut source)


@_coconut_tco  #898 (line in Coconut source)
def guard(cond: bool) -> T.Any:  #898 (line in Coconut source)
    """
    guard :: Alternative f => Bool -> f ()
    """  #901 (line in Coconut source)
    if cond:  #902 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #902 (line in Coconut source)
    return empty  #902 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guard)  #898 (line in Coconut source)


@_coconut_tco  #905 (line in Coconut source)
def optional(xs: T.Any) -> T.Any:  #905 (line in Coconut source)
    """
    import Control.Applicative
    optional :: Alternative f => f a -> f (Maybe a)
    """  #909 (line in Coconut source)
    from prelude.base.types import Just  #910 (line in Coconut source)
    from prelude.base.types import nothing  #910 (line in Coconut source)
    return _coconut_tail_call_of((alt))(fmap(Just, xs), pure(nothing))  #911 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #905 (line in Coconut source)


if TYPE_CHECKING:  #914 (line in Coconut source)
    @_coconut_tco  #914 (line in Coconut source)
    def onwards(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #914 (line in Coconut source)
        """bind, without going a level deeper if there's no action to run."""  #914 (line in Coconut source)

        if _coconut.isinstance(m, Pure):  #917 (line in Coconut source)
            x = m.val  #917 (line in Coconut source)
            return func(x)  #917 (line in Coconut source)
        return (bind)(m, func)  #918 (line in Coconut source)


else:  #914 (line in Coconut source)
    @_coconut_tco  #914 (line in Coconut source)
    @_coconut_match_params('0 m, func', {"m": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #914 (line in Coconut source)
    def onwards(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #914 (line in Coconut source)
        """bind, without going a level deeper if there's no action to run."""  #914 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #914 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #914 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #914 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #914 (line in Coconut source)
        if not _coconut_match_check_11:  #917 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #917 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #917 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[0]  #917 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #917 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_126, Pure):  #917 (line in Coconut source)
                    _coconut_match_temp_128 = _coconut_match_data_fields(_coconut_match_temp_126, Pure, 'Pure', 1)  #917 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_127  #917 (line in Coconut source)
                    if _coconut_match_temp_128 is not None:  #917 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_128[0]  #917 (line in Coconut source)
                        if not _coconut_match_kwargs:  #917 (line in Coconut source)
                            _coconut_match_check_11 = True  #917 (line in Coconut source)
            if _coconut_match_check_11:  #917 (line in Coconut source)
                x = _coconut_match_set_name_x  #917 (line in Coconut source)
                func = _coconut_match_set_name_func  #917 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #917 (line in Coconut source)

        if not _coconut_match_check_11:  #918 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #918 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #918 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #918 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #918 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_129  #918 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_130  #918 (line in Coconut source)
                if not _coconut_match_kwargs:  #918 (line in Coconut source)
                    _coconut_match_check_11 = True  #918 (line in Coconut source)
            if _coconut_match_check_11:  #918 (line in Coconut source)
                m = _coconut_match_set_name_m  #918 (line in Coconut source)
                func = _coconut_match_set_name_func  #918 (line in Coconut source)

                return _coconut_tail_call_of((bind))(m, func)  #918 (line in Coconut source)



        if _coconut_match_check_11 is False:  #914 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def onwards', _coconut_match_args, _coconut_match_kwargs)  #914 (line in Coconut source)




__all__ = [  #921 (line in Coconut source)
    "onwards",  #922 (line in Coconut source)
    "bot",  #923 (line in Coconut source)
    "Monadic",  #924 (line in Coconut source)
    "Polymorphic",  #925 (line in Coconut source)
    "Pure",  #926 (line in Coconut source)
    "Fail",  #927 (line in Coconut source)
    "Mempty",  #928 (line in Coconut source)
    "Empty",  #929 (line in Coconut source)
    "Deferred",  #930 (line in Coconut source)
    "DeferredBind",  #931 (line in Coconut source)
    "Lift",  #932 (line in Coconut source)
    "LiftIO",  #933 (line in Coconut source)
    "lift",  #934 (line in Coconut source)
    "liftIO",  #935 (line in Coconut source)
    "rebuild",  #936 (line in Coconut source)
    "pure_as",  #937 (line in Coconut source)
    "fail_as",  #938 (line in Coconut source)
    "mempty_as",  #939 (line in Coconut source)
    "empty_as",  #940 (line in Coconut source)
    "mempty",  #941 (line in Coconut source)
    "empty",  #942 (line in Coconut source)
    "pure",  #943 (line in Coconut source)
    "return_",  #944 (line in Coconut source)
    "fail",  #945 (line in Coconut source)
    "asTypeOf",  #946 (line in Coconut source)
    "asActionOf",  #947 (line in Coconut source)
    "SupportsFmap",  #948 (line in Coconut source)
    "fmap",  #949 (line in Coconut source)
    "fmapConst",  #950 (line in Coconut source)
    "fmapFlipped",  #951 (line in Coconut source)
    "fmapConstFlipped",  #952 (line in Coconut source)
    "void",  #953 (line in Coconut source)
    "ap",  #954 (line in Coconut source)
    "liftA",  #955 (line in Coconut source)
    "liftA2",  #956 (line in Coconut source)
    "liftA3",  #957 (line in Coconut source)
    "seqAr",  #958 (line in Coconut source)
    "seqAl",  #959 (line in Coconut source)
    "apFlipped",  #960 (line in Coconut source)
    "SupportsBind",  #961 (line in Coconut source)
    "bind",  #962 (line in Coconut source)
    "bindFrom",  #963 (line in Coconut source)
    "seqM",  #964 (line in Coconut source)
    "join",  #965 (line in Coconut source)
    "kleisli",  #966 (line in Coconut source)
    "kleisliFrom",  #967 (line in Coconut source)
    "liftM",  #968 (line in Coconut source)
    "liftM2",  #969 (line in Coconut source)
    "mappend",  #970 (line in Coconut source)
    "mconcat",  #971 (line in Coconut source)
    "sconcat",  #972 (line in Coconut source)
    "stimes",  #973 (line in Coconut source)
    "alt",  #974 (line in Coconut source)
    "mplus",  #975 (line in Coconut source)
    "mzero",  #976 (line in Coconut source)
    "guard",  #977 (line in Coconut source)
    "optional"]  #978 (line in Coconut source)
