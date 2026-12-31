#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe2c40c29

# Compiled with Coconut version 3.4.0-post_dev124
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
    _coconut_header_info = ('3.4.0-post_dev124', '39', True)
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
        from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
        _coconut_after_mypy()
    else:
        from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

    #: the method that another monad has if it can do the same (transformers all can, if one inside of them does)
    _primitive: str = "__lift__"  #92 (line in Coconut source)

    def generalize(self) -> T.Any:  #94 (line in Coconut source)
        """The same action in any monad that supports it, as a placeholder."""  #95 (line in Coconut source)
        raise NotImplementedError  #96 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #98 (line in Coconut source)
        raise NotImplementedError  #99 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #99 (line in Coconut source)

def _type_of(example: T.Any) -> type:  #102 (line in Coconut source)
    return example if (isinstance)(example, type) else type(example)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_of)  #102 (line in Coconut source)


def _is_plain_tuple(example: T.Any) -> bool:  #106 (line in Coconut source)
    return _type_of(example) is tuple  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_plain_tuple)  #106 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def _is_data(x: T.Any) -> bool:  #110 (line in Coconut source)
    """Whether x is a value of a data type."""  #111 (line in Coconut source)
    if TYPE_CHECKING:  #112 (line in Coconut source)
        return (isinstance)(x, tuple) and not (_is_plain_tuple)(x) and (hasattr)(x, "_fields")  #112 (line in Coconut source)
    else:  #112 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(x, tuple)  #112 (line in Coconut source)
        if not _coconut_tail_operand_0:  #112 (line in Coconut source)
            return _coconut_tail_operand_0  #112 (line in Coconut source)
        if (_is_plain_tuple)(x):  #112 (line in Coconut source)
            return False  #112 (line in Coconut source)
        return _coconut_tail_call_of((hasattr))(x, "_fields")  #112 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_data)  #110 (line in Coconut source)


def _is_function(obj: T.Any) -> bool:  #115 (line in Coconut source)
    """Whether obj should get the function (reader) instances."""  #116 (line in Coconut source)
    return callable(obj) and not (isinstance)(obj, (_Iterable, Polymorphic))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_function)  #115 (line in Coconut source)


def _is_subtype(example: T.Any, classes: _coconut.typing.Union[type, T.Tuple[type, ...]]) -> bool:  #120 (line in Coconut source)
    return (issubclass)(_type_of(example), classes)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subtype)  #120 (line in Coconut source)


if TYPE_CHECKING:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    def rebuild(example: T.Any, items: _coconut.typing.Iterable[T.Any]) -> T.Any:  #124 (line in Coconut source)
        """Build a container like example (an instance or a type) holding items."""  #124 (line in Coconut source)

        _coconut_case_example_0 = example  #128 (line in Coconut source)
        if _is_subtype(_coconut_case_example_0, str):  #128 (line in Coconut source)
            chars = tuple(items)  #129 (line in Coconut source)
            return (  #130 (line in Coconut source)
                "".join(chars)  #131 (line in Coconut source)
                if all(((isinstance)(c, str) and len(c) == 1 for c in chars))  #132 (line in Coconut source)
                else list(chars))  #133 (line in Coconut source)
        _coconut_case_example_1 = _coconut_sentinel  #135 (line in Coconut source)
        if _is_subtype(_coconut_case_example_1, (bytes, bytearray)):  #135 (line in Coconut source)
            byte_values = tuple(items)  #136 (line in Coconut source)
            return (  #137 (line in Coconut source)
                list(byte_values)  #138 (line in Coconut source)
                if not all(((isinstance)(b, int) and 0 <= b < 256 for b in byte_values))  #139 (line in Coconut source)
                else bytearray(byte_values) if _is_subtype(_coconut_case_example_1, bytearray)  #140 (line in Coconut source)
                else bytes(byte_values))  #141 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #143 (line in Coconut source)
        if _is_subtype(_coconut_case_example_2, (range, _MappingView)):  #143 (line in Coconut source)
            return list(items)  #143 (line in Coconut source)
        _coconut_case_example_3 = _coconut_sentinel  # type: ignore  #144 (line in Coconut source)
        if _is_subtype(_coconut_case_example_3, _Mapping):  # type: ignore  #144 (line in Coconut source)
            return _type_of(_coconut_case_example_3)(items)  # type: ignore  #144 (line in Coconut source)
        _coconut_case_example_4 = _coconut_sentinel  #145 (line in Coconut source)
        if _is_subtype(_coconut_case_example_4, _Iterator) or not _is_subtype(_coconut_case_example_4, _Iterable):  #148 (line in Coconut source)
            return iter(tuple(items))  #149 (line in Coconut source)
        _coconut_case_example_5 = _coconut_sentinel  #150 (line in Coconut source)
        return makedata(_type_of(_coconut_case_example_5), *items, fallback_to_init=True)  #150 (line in Coconut source)


else:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    @_coconut_match_params('0 example, items', {"example": 'T.Any', "items": '_coconut.typing.Iterable[T.Any]', "return": 'T.Any'})  #124 (line in Coconut source)
    def rebuild(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)
        """Build a container like example (an instance or a type) holding items."""  #124 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #124 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #124 (line in Coconut source)
        # a String, or a [Char] if the items aren't all Chars
        if not _coconut_match_check_0:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #128 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #128 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_0  #128 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_1  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                example = _coconut_match_set_name_example  #128 (line in Coconut source)
                items = _coconut_match_set_name_items  #128 (line in Coconut source)
                if _is_subtype(example, str):  #128 (line in Coconut source)

                    chars = tuple(items)  #129 (line in Coconut source)
                    return ("".join(chars)  #131 (line in Coconut source)
                        if all(((isinstance)(c, str) and len(c) == 1 for c in chars))  #132 (line in Coconut source)
                        else list(chars))  #133 (line in Coconut source)
                else:  #128 (line in Coconut source)
                    _coconut_match_check_0 = False  #128 (line in Coconut source)

        if not _coconut_match_check_0:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #135 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #135 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #135 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_2  #135 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_3  #135 (line in Coconut source)
                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                    _coconut_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_match_check_0:  #135 (line in Coconut source)
                example = _coconut_match_set_name_example  #135 (line in Coconut source)
                items = _coconut_match_set_name_items  #135 (line in Coconut source)
                if _is_subtype(example, (bytes, bytearray)):  #135 (line in Coconut source)

                    byte_values = tuple(items)  #136 (line in Coconut source)
                    if not all(((isinstance)(b, int) and 0 <= b < 256 for b in byte_values)):  #139 (line in Coconut source)
                        return list(byte_values)  #138 (line in Coconut source)
                    if _is_subtype(example, bytearray):  #140 (line in Coconut source)
                        return _coconut_tail_call_of(bytearray)(byte_values)  #140 (line in Coconut source)
                    return bytes(byte_values)  #141 (line in Coconut source)
                else:  #135 (line in Coconut source)
                    _coconut_match_check_0 = False  #135 (line in Coconut source)

        if not _coconut_match_check_0:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #143 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #143 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  #143 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_5  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_0 = True  #143 (line in Coconut source)
            if _coconut_match_check_0:  #143 (line in Coconut source)
                example = _coconut_match_set_name_example  #143 (line in Coconut source)
                items = _coconut_match_set_name_items  #143 (line in Coconut source)
                if _is_subtype(example, (range, _MappingView)):  #143 (line in Coconut source)

                    return list(items)  #143 (line in Coconut source)
                else:  #143 (line in Coconut source)
                    _coconut_match_check_0 = False  #143 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #144 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  # type: ignore  #144 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  # type: ignore  #144 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  # type: ignore  #144 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_6  # type: ignore  #144 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_7  # type: ignore  #144 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #144 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #144 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #144 (line in Coconut source)
                example = _coconut_match_set_name_example  # type: ignore  #144 (line in Coconut source)
                items = _coconut_match_set_name_items  # type: ignore  #144 (line in Coconut source)
                if _is_subtype(example, _Mapping):  # type: ignore  #144 (line in Coconut source)

                    return _coconut_tail_call_of(_type_of(example))(items)  # type: ignore  #144 (line in Coconut source)
                else:  # type: ignore  #144 (line in Coconut source)
                    _coconut_match_check_0 = False  # type: ignore  #144 (line in Coconut source)

        if not _coconut_match_check_0:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #145 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #145 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_8  #145 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_9  #145 (line in Coconut source)
                if not _coconut_match_kwargs:  #145 (line in Coconut source)
                    _coconut_match_check_0 = True  #145 (line in Coconut source)
            if _coconut_match_check_0:  #145 (line in Coconut source)
                example = _coconut_match_set_name_example  #145 (line in Coconut source)
                items = _coconut_match_set_name_items  #145 (line in Coconut source)
                if _is_subtype(example, _Iterator) or not _is_subtype(example, _Iterable):  #148 (line in Coconut source)

                    return iter(tuple(items))  #149 (line in Coconut source)
                else:  #148 (line in Coconut source)
                    _coconut_match_check_0 = False  #145 (line in Coconut source)

        if not _coconut_match_check_0:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #150 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #150 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_10  #150 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_11  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)
                example = _coconut_match_set_name_example  #150 (line in Coconut source)
                items = _coconut_match_set_name_items  #150 (line in Coconut source)

                return makedata(_type_of(example), *items, fallback_to_init=True)  #150 (line in Coconut source)



        if _coconut_match_check_0 is False:  #124 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rebuild', _coconut_match_args, _coconut_match_kwargs)  #124 (line in Coconut source)




@_coconut_tco  #153 (line in Coconut source)
def is_expected(x: T.Any) -> bool:  #153 (line in Coconut source)
    """
    Whether x is a Coconut Expected. Each separately compiled Coconut package
    has its own Expected class, so this recognizes any of them by interface.
    """  #157 (line in Coconut source)
    if TYPE_CHECKING:  #158 (line in Coconut source)
        return (isinstance)(x, Expected) or (  #158 (line in Coconut source)
            type(x).__name__ == "Expected"  #159 (line in Coconut source)
            and (hasattr)(x, "and_then") and  #160 (line in Coconut source)
            (hasattr)(x, "result_or_else"))  #161 (line in Coconut source)
    else:  #158 (line in Coconut source)
        _coconut_tail_operand_1 = (isinstance)(x, Expected)  #158 (line in Coconut source)
        if _coconut_tail_operand_1:  #159 (line in Coconut source)
            return _coconut_tail_operand_1  #159 (line in Coconut source)
        _coconut_tail_operand_1 = type(x).__name__ == "Expected"  #159 (line in Coconut source)
        if not _coconut_tail_operand_1:  #160 (line in Coconut source)
            return _coconut_tail_operand_1  #160 (line in Coconut source)
        _coconut_tail_operand_1 = (hasattr)(x, "and_then")  #160 (line in Coconut source)
        if not _coconut_tail_operand_1:  #161 (line in Coconut source)
            return _coconut_tail_operand_1  #161 (line in Coconut source)
        return _coconut_tail_call_of((hasattr))(x, "result_or_else")  #161 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_expected)  #153 (line in Coconut source)


def _function_value(example: T.Any) -> bool:  #165 (line in Coconut source)
    """Whether example is a function (rather than a type), for the function instances."""  #166 (line in Coconut source)
    return _is_function(example) and not (isinstance)(example, type)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_value)  #165 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def _iterable_like(example: T.Any) -> bool:  #170 (line in Coconut source)
    """Whether example is an iterable or an iterable type, for the list instances."""  #171 (line in Coconut source)
    if TYPE_CHECKING:  #172 (line in Coconut source)
        return (isinstance)(example, _Iterable) or _is_subtype(example, _Iterable)  #172 (line in Coconut source)
    else:  #172 (line in Coconut source)
        _coconut_tail_operand_2 = (isinstance)(example, _Iterable)  #172 (line in Coconut source)
        if _coconut_tail_operand_2:  #172 (line in Coconut source)
            return _coconut_tail_operand_2  #172 (line in Coconut source)
        return _coconut_tail_call_of(_is_subtype)(example, _Iterable)  #172 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iterable_like)  #170 (line in Coconut source)


if TYPE_CHECKING:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def pure_as(x: T.Any, example: T.Any) -> T.Any:  #175 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #175 (line in Coconut source)

        _coconut_case_x_0 = x  #178 (line in Coconut source)
        _coconut_case_example_6 = example  #178 (line in Coconut source)
        if (defines)(_coconut_case_example_6, "__pure__"):  #178 (line in Coconut source)
            return method(_coconut_case_example_6, "__pure__")(_coconut_case_x_0)  #178 (line in Coconut source)
        _coconut_case_item_0 = example  #179 (line in Coconut source)
        if _coconut.bool():  #179 (line in Coconut source)
            _coconut_case_example_7 = _coconut_sentinel  #179 (line in Coconut source)
            return type(_coconut_case_example_7)(x)  #179 (line in Coconut source)
        _coconut_case_example_8 = _coconut_sentinel  #180 (line in Coconut source)
        _coconut_case_x_1 = x  #180 (line in Coconut source)
        if _coconut_case_example_8 is Expected:  #180 (line in Coconut source)
            return Expected(_coconut_case_x_1)  #180 (line in Coconut source)
        _coconut_case_item_1 = example  #181 (line in Coconut source)
        if _coconut.bool():  #181 (line in Coconut source)
            _coconut_case_example_9 = _coconut_sentinel  #181 (line in Coconut source)
            return const(x)  #181 (line in Coconut source)
        _coconut_case_item_2 = example  #182 (line in Coconut source)
        if _coconut.bool():  #182 (line in Coconut source)
            _coconut_case_example_10 = _coconut_sentinel  #182 (line in Coconut source)
            return rebuild(_coconut_case_example_10, (x,))  #182 (line in Coconut source)
        _coconut_case_example_11 = _coconut_sentinel  #183 (line in Coconut source)
        return noInstance("Applicative", _coconut_case_example_11)  #183 (line in Coconut source)


else:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    @_coconut_match_params('0 x, example', {"x": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #175 (line in Coconut source)
    def pure_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #175 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #175 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #175 (line in Coconut source)
        if not _coconut_match_check_1:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #178 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #178 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #178 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #178 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_13  #178 (line in Coconut source)
                if not _coconut_match_kwargs:  #178 (line in Coconut source)
                    _coconut_match_check_1 = True  #178 (line in Coconut source)
            if _coconut_match_check_1:  #178 (line in Coconut source)
                x = _coconut_match_set_name_x  #178 (line in Coconut source)
                example = _coconut_match_set_name_example  #178 (line in Coconut source)
                if (defines)(example, "__pure__"):  #178 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__pure__"))(x)  #178 (line in Coconut source)
                else:  #178 (line in Coconut source)
                    _coconut_match_check_1 = False  #178 (line in Coconut source)

        if not _coconut_match_check_1:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #179 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #179 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #179 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_15):  #179 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_15  #179 (line in Coconut source)
                    if not _coconut_match_kwargs:  #179 (line in Coconut source)
                        _coconut_match_check_1 = True  #179 (line in Coconut source)
            if _coconut_match_check_1:  #179 (line in Coconut source)
                x = _coconut_match_set_name_x  #179 (line in Coconut source)
                example = _coconut_match_set_name_example  #179 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(x)  #179 (line in Coconut source)

        if not _coconut_match_check_1:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #180 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #180 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #180 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_17  #180 (line in Coconut source)
                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                    _coconut_match_check_1 = True  #180 (line in Coconut source)
            if _coconut_match_check_1:  #180 (line in Coconut source)
                x = _coconut_match_set_name_x  #180 (line in Coconut source)
                example = _coconut_match_set_name_example  #180 (line in Coconut source)
                if example is Expected:  #180 (line in Coconut source)

                    return _coconut_tail_call_of(Expected)(x)  #180 (line in Coconut source)
                else:  #180 (line in Coconut source)
                    _coconut_match_check_1 = False  #180 (line in Coconut source)

        if not _coconut_match_check_1:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #181 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #181 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_18  #181 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_19):  #181 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_19  #181 (line in Coconut source)
                    if not _coconut_match_kwargs:  #181 (line in Coconut source)
                        _coconut_match_check_1 = True  #181 (line in Coconut source)
            if _coconut_match_check_1:  #181 (line in Coconut source)
                x = _coconut_match_set_name_x  #181 (line in Coconut source)
                example = _coconut_match_set_name_example  #181 (line in Coconut source)

                return const(x)  #181 (line in Coconut source)

        if not _coconut_match_check_1:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #182 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #182 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_20  #182 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_21):  #182 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_21  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_1 = True  #182 (line in Coconut source)
            if _coconut_match_check_1:  #182 (line in Coconut source)
                x = _coconut_match_set_name_x  #182 (line in Coconut source)
                example = _coconut_match_set_name_example  #182 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, (x,))  #182 (line in Coconut source)

        if not _coconut_match_check_1:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #183 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_22  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_1 = True  #183 (line in Coconut source)
            if _coconut_match_check_1:  #183 (line in Coconut source)
                example = _coconut_match_set_name_example  #183 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Applicative", example)  #183 (line in Coconut source)



        if _coconut_match_check_1 is False:  #175 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pure_as', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)




if TYPE_CHECKING:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    def fail_as(msg: str, example: T.Any) -> T.Any:  #186 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #186 (line in Coconut source)

        _coconut_case_example_12 = example  #189 (line in Coconut source)
        if (defines)(_coconut_case_example_12, "__fail__"):  #189 (line in Coconut source)
            return method(_coconut_case_example_12, "__fail__")(msg)  #189 (line in Coconut source)
        _coconut_case_item_3 = example  #190 (line in Coconut source)
        if _coconut.bool():  #190 (line in Coconut source)
            _coconut_case_example_13 = _coconut_sentinel  #190 (line in Coconut source)
            return type(_coconut_case_example_13)(error=ValueError(msg))  #190 (line in Coconut source)
        _coconut_case_example_14 = _coconut_sentinel  #191 (line in Coconut source)
        if _coconut_case_example_14 is Expected:  #191 (line in Coconut source)
            return Expected(error=ValueError(msg))  #191 (line in Coconut source)
        _coconut_case_item_4 = example  #192 (line in Coconut source)
        if _coconut.bool():  #192 (line in Coconut source)
            _coconut_case_example_15 = _coconut_sentinel  #192 (line in Coconut source)
            return rebuild(_coconut_case_example_15, ())  #192 (line in Coconut source)
        raise ValueError(msg)  #194 (line in Coconut source)


else:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    @_coconut_match_params('0 msg, example', {"msg": 'str', "example": 'T.Any', "return": 'T.Any'})  #186 (line in Coconut source)
    def fail_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #186 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #186 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #186 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #186 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #186 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #186 (line in Coconut source)
        if not _coconut_match_check_2:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #189 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #189 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_23  #189 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_24  #189 (line in Coconut source)
                if not _coconut_match_kwargs:  #189 (line in Coconut source)
                    _coconut_match_check_2 = True  #189 (line in Coconut source)
            if _coconut_match_check_2:  #189 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #189 (line in Coconut source)
                example = _coconut_match_set_name_example  #189 (line in Coconut source)
                if (defines)(example, "__fail__"):  #189 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__fail__"))(msg)  #189 (line in Coconut source)
                else:  #189 (line in Coconut source)
                    _coconut_match_check_2 = False  #189 (line in Coconut source)

        if not _coconut_match_check_2:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #190 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #190 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_25  #190 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_26):  #190 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_26  #190 (line in Coconut source)
                    if not _coconut_match_kwargs:  #190 (line in Coconut source)
                        _coconut_match_check_2 = True  #190 (line in Coconut source)
            if _coconut_match_check_2:  #190 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #190 (line in Coconut source)
                example = _coconut_match_set_name_example  #190 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(error=ValueError(msg))  #190 (line in Coconut source)

        if not _coconut_match_check_2:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #191 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #191 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_27  #191 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_28  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_2 = True  #191 (line in Coconut source)
            if _coconut_match_check_2:  #191 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #191 (line in Coconut source)
                example = _coconut_match_set_name_example  #191 (line in Coconut source)
                if example is Expected:  #191 (line in Coconut source)

                    return _coconut_tail_call_of(Expected)(error=ValueError(msg))  #191 (line in Coconut source)
                else:  #191 (line in Coconut source)
                    _coconut_match_check_2 = False  #191 (line in Coconut source)

        if not _coconut_match_check_2:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #192 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #192 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_29):  #192 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_29  #192 (line in Coconut source)
                    if not _coconut_match_kwargs:  #192 (line in Coconut source)
                        _coconut_match_check_2 = True  #192 (line in Coconut source)
            if _coconut_match_check_2:  #192 (line in Coconut source)
                example = _coconut_match_set_name_example  #192 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #192 (line in Coconut source)

        if not _coconut_match_check_2:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("msg" not in _coconut_match_kwargs):  #193 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[0]  #193 (line in Coconut source)
                if not _coconut_match_kwargs:  #193 (line in Coconut source)
                    _coconut_match_check_2 = True  #193 (line in Coconut source)
            if _coconut_match_check_2:  #193 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #193 (line in Coconut source)

                raise ValueError(msg)  #194 (line in Coconut source)



        if _coconut_match_check_2 is False:  #186 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fail_as', _coconut_match_args, _coconut_match_kwargs)  #186 (line in Coconut source)




if TYPE_CHECKING:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    def mempty_as(example: T.Any) -> T.Any:  #197 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #197 (line in Coconut source)

        _coconut_case_example_16 = example  #200 (line in Coconut source)
        if (defines)(_coconut_case_example_16, "__mempty__"):  #200 (line in Coconut source)
            return method(_coconut_case_example_16, "__mempty__")()  #200 (line in Coconut source)
        _coconut_case_example_17 = _coconut_sentinel  #201 (line in Coconut source)
        if _coconut_case_example_17 is None or _coconut_case_example_17 is type(None):  #201 (line in Coconut source)
            return None  #201 (line in Coconut source)
        _coconut_case_example_18 = _coconut_sentinel  #202 (line in Coconut source)
        if _is_plain_tuple(_coconut_case_example_18) and not (isinstance)(_coconut_case_example_18, type):  #204 (line in Coconut source)
            return tuple((mempty_as(x) for x in _coconut_case_example_18))  #205 (line in Coconut source)
        _coconut_case_item_5 = example  #206 (line in Coconut source)
        if _coconut.bool():  #206 (line in Coconut source)
            _coconut_case_example_19 = _coconut_sentinel  #206 (line in Coconut source)
            return const(mempty)  #206 (line in Coconut source)
        _coconut_case_example_20 = _coconut_sentinel  #207 (line in Coconut source)
        if _is_subtype(_coconut_case_example_20, (bool, int, float, complex)):  #207 (line in Coconut source)
            raise TypeError(  #208 (line in Coconut source)
                "numbers have multiple Monoid instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #209 (line in Coconut source)
        _coconut_case_item_6 = example  #211 (line in Coconut source)
        if _coconut.bool():  #211 (line in Coconut source)
            _coconut_case_example_21 = _coconut_sentinel  #211 (line in Coconut source)
            return rebuild(_coconut_case_example_21, ())  #211 (line in Coconut source)
        _coconut_case_example_22 = _coconut_sentinel  #212 (line in Coconut source)
        return noInstance("Monoid", _coconut_case_example_22)  #212 (line in Coconut source)


else:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #197 (line in Coconut source)
    def mempty_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #197 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #197 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #197 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #197 (line in Coconut source)
        if not _coconut_match_check_3:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #200 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_30  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_3 = True  #200 (line in Coconut source)
            if _coconut_match_check_3:  #200 (line in Coconut source)
                example = _coconut_match_set_name_example  #200 (line in Coconut source)
                if (defines)(example, "__mempty__"):  #200 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__mempty__"))()  #200 (line in Coconut source)
                else:  #200 (line in Coconut source)
                    _coconut_match_check_3 = False  #200 (line in Coconut source)

        if not _coconut_match_check_3:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #201 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #201 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_31  #201 (line in Coconut source)
                if not _coconut_match_kwargs:  #201 (line in Coconut source)
                    _coconut_match_check_3 = True  #201 (line in Coconut source)
            if _coconut_match_check_3:  #201 (line in Coconut source)
                example = _coconut_match_set_name_example  #201 (line in Coconut source)
                if example is None or example is type(None):  #201 (line in Coconut source)

                    return None  #201 (line in Coconut source)
                else:  #201 (line in Coconut source)
                    _coconut_match_check_3 = False  #201 (line in Coconut source)

        if not _coconut_match_check_3:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #202 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #202 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_32  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_3 = True  #202 (line in Coconut source)
            if _coconut_match_check_3:  #202 (line in Coconut source)
                example = _coconut_match_set_name_example  #202 (line in Coconut source)
                if _is_plain_tuple(example) and not (isinstance)(example, type):  #204 (line in Coconut source)

                    return tuple((mempty_as(x) for x in example))  #205 (line in Coconut source)
                else:  #204 (line in Coconut source)
                    _coconut_match_check_3 = False  #202 (line in Coconut source)

        if not _coconut_match_check_3:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #206 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #206 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_33):  #206 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_33  #206 (line in Coconut source)
                    if not _coconut_match_kwargs:  #206 (line in Coconut source)
                        _coconut_match_check_3 = True  #206 (line in Coconut source)
            if _coconut_match_check_3:  #206 (line in Coconut source)
                example = _coconut_match_set_name_example  #206 (line in Coconut source)

                return const(mempty)  #206 (line in Coconut source)

        if not _coconut_match_check_3:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #207 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_34  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_3 = True  #207 (line in Coconut source)
            if _coconut_match_check_3:  #207 (line in Coconut source)
                example = _coconut_match_set_name_example  #207 (line in Coconut source)
                if _is_subtype(example, (bool, int, float, complex)):  #207 (line in Coconut source)

                    raise TypeError(  #208 (line in Coconut source)
                        "numbers have multiple Monoid instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #209 (line in Coconut source)
                else:  #207 (line in Coconut source)
                    _coconut_match_check_3 = False  #207 (line in Coconut source)

        if not _coconut_match_check_3:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #211 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #211 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_35):  #211 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_35  #211 (line in Coconut source)
                    if not _coconut_match_kwargs:  #211 (line in Coconut source)
                        _coconut_match_check_3 = True  #211 (line in Coconut source)
            if _coconut_match_check_3:  #211 (line in Coconut source)
                example = _coconut_match_set_name_example  #211 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #211 (line in Coconut source)

        if not _coconut_match_check_3:  #212 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #212 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #212 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_36  #212 (line in Coconut source)
                if not _coconut_match_kwargs:  #212 (line in Coconut source)
                    _coconut_match_check_3 = True  #212 (line in Coconut source)
            if _coconut_match_check_3:  #212 (line in Coconut source)
                example = _coconut_match_set_name_example  #212 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Monoid", example)  #212 (line in Coconut source)



        if _coconut_match_check_3 is False:  #197 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mempty_as', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)




if TYPE_CHECKING:  #215 (line in Coconut source)
    @_coconut_tco  #215 (line in Coconut source)
    def empty_as(example: T.Any) -> T.Any:  #215 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #215 (line in Coconut source)

        _coconut_case_example_23 = example  #218 (line in Coconut source)
        if (defines)(_coconut_case_example_23, "__empty__"):  #218 (line in Coconut source)
            return method(_coconut_case_example_23, "__empty__")()  #218 (line in Coconut source)
        # (a monad transformer's: the inner monad's)
        _coconut_case_example_24 = _coconut_sentinel  #220 (line in Coconut source)
        if (defines)(_coconut_case_example_24, "__controlT__"):  #220 (line in Coconut source)
            return method(_coconut_case_example_24, "__controlT__")(  #220 (line in Coconut source)
                lambda _: empty)  #221 (line in Coconut source)
        _coconut_case_item_7 = example  #223 (line in Coconut source)
        if _coconut.bool():  #223 (line in Coconut source)
            _coconut_case_example_25 = _coconut_sentinel  #223 (line in Coconut source)
            return rebuild(_coconut_case_example_25, ())  #223 (line in Coconut source)
        _coconut_case_example_26 = _coconut_sentinel  #224 (line in Coconut source)
        return noInstance("Alternative", _coconut_case_example_26)  #224 (line in Coconut source)


else:  #215 (line in Coconut source)
    @_coconut_tco  #215 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #215 (line in Coconut source)
    def empty_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #215 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #215 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #215 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #215 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #215 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #215 (line in Coconut source)
        if not _coconut_match_check_4:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #218 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #218 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_37  #218 (line in Coconut source)
                if not _coconut_match_kwargs:  #218 (line in Coconut source)
                    _coconut_match_check_4 = True  #218 (line in Coconut source)
            if _coconut_match_check_4:  #218 (line in Coconut source)
                example = _coconut_match_set_name_example  #218 (line in Coconut source)
                if (defines)(example, "__empty__"):  #218 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__empty__"))()  #218 (line in Coconut source)

                else:  #218 (line in Coconut source)
                    _coconut_match_check_4 = False  #218 (line in Coconut source)

        if not _coconut_match_check_4:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #220 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #220 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_38  #220 (line in Coconut source)
                if not _coconut_match_kwargs:  #220 (line in Coconut source)
                    _coconut_match_check_4 = True  #220 (line in Coconut source)
            if _coconut_match_check_4:  #220 (line in Coconut source)
                example = _coconut_match_set_name_example  #220 (line in Coconut source)
                if (defines)(example, "__controlT__"):  #220 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__controlT__"))(  #220 (line in Coconut source)
                        lambda _: empty)  #221 (line in Coconut source)
                else:  #220 (line in Coconut source)
                    _coconut_match_check_4 = False  #220 (line in Coconut source)

        if not _coconut_match_check_4:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #223 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #223 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_39):  #223 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_39  #223 (line in Coconut source)
                    if not _coconut_match_kwargs:  #223 (line in Coconut source)
                        _coconut_match_check_4 = True  #223 (line in Coconut source)
            if _coconut_match_check_4:  #223 (line in Coconut source)
                example = _coconut_match_set_name_example  #223 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #223 (line in Coconut source)

        if not _coconut_match_check_4:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #224 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #224 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_40  #224 (line in Coconut source)
                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                    _coconut_match_check_4 = True  #224 (line in Coconut source)
            if _coconut_match_check_4:  #224 (line in Coconut source)
                example = _coconut_match_set_name_example  #224 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Alternative", example)  #224 (line in Coconut source)



        if _coconut_match_check_4 is False:  #215 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def empty_as', _coconut_match_args, _coconut_match_kwargs)  #215 (line in Coconut source)




class Pure(_coconut.collections.namedtuple("Pure", ('val',)), Polymorphic):  #227 (line in Coconut source)
    """
    pure(x) before it knows what Applicative it's in;
    resolved using the __pure__ method (see asTypeOf)
    """  #231 (line in Coconut source)

    __slots__ = ()  #227 (line in Coconut source)
    _coconut_is_data = True  #227 (line in Coconut source)
    __match_args__ = ('val',)  #227 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #227 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #227 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #227 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #227 (line in Coconut source)
    def __eq__(self, other):  #227 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #227 (line in Coconut source)
    def __hash__(self):  #227 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #227 (line in Coconut source)
    if not TYPE_CHECKING:  #227 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #227 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #227 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #227 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #227 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (val,) = _coconut.data_field_getters(1)  #227 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #227 (line in Coconut source)

    @_coconut_tco  #233 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #233 (line in Coconut source)
        return _coconut_tail_call_of(pure_as)(self.val, example)  #234 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #236 (line in Coconut source)
        return Pure(func(self.val))  #237 (line in Coconut source)


    @_coconut_tco  #239 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #239 (line in Coconut source)
        return _coconut_tail_call_of(func)(self.val)  #240 (line in Coconut source)


    def __call__(self, *args: T.Any, **kwargs: T.Any) -> T.Any:  #242 (line in Coconut source)
        """pure in the function (reader) Applicative ignores its argument"""  #243 (line in Coconut source)
        return self.val  #244 (line in Coconut source)


    def __repr__(self) -> str:  #246 (line in Coconut source)
        return "pure(" + repr(self.val) + ")"  #247 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('val',))  #247 (line in Coconut source)

class Fail(_coconut.collections.namedtuple("Fail", ('msg',)), Polymorphic):  #250 (line in Coconut source)
    """
    fail(msg) before it knows what MonadFail it's in;
    resolved using the __fail__ method (see asTypeOf)
    """  #254 (line in Coconut source)

    __slots__ = ()  #250 (line in Coconut source)
    _coconut_is_data = True  #250 (line in Coconut source)
    __match_args__ = ('msg',)  #250 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #250 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #250 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #250 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #250 (line in Coconut source)
    def __eq__(self, other):  #250 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #250 (line in Coconut source)
    def __hash__(self):  #250 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #250 (line in Coconut source)
    if not TYPE_CHECKING:  #250 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #250 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #250 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #250 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #250 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #250 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #250 (line in Coconut source)

    @_coconut_tco  #256 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #256 (line in Coconut source)
        return _coconut_tail_call_of(fail_as)(self.msg, example)  #257 (line in Coconut source)


    def __bool__(self) -> bool:  #259 (line in Coconut source)
        return False  #259 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #261 (line in Coconut source)
        return self  #261 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #263 (line in Coconut source)
        return self  #263 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #265 (line in Coconut source)
        return []  #265 (line in Coconut source)


    def __repr__(self) -> str:  #267 (line in Coconut source)
        return "fail(" + repr(self.msg) + ")"  #268 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #268 (line in Coconut source)

class Deferred(_coconut.collections.namedtuple("Deferred", ('inner', 'op')), Polymorphic):  #271 (line in Coconut source)
    """
    The result of fmap, etc., on a placeholder that can't be applied until
    the placeholder's type is known (like lift(m) or liftIO(io)); resolving
    it resolves inner and then applies op.
    """  #276 (line in Coconut source)

    __slots__ = ()  #271 (line in Coconut source)
    _coconut_is_data = True  #271 (line in Coconut source)
    __match_args__ = ('inner', 'op')  #271 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #271 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #271 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #271 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #271 (line in Coconut source)
    def __eq__(self, other):  #271 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #271 (line in Coconut source)
    def __hash__(self):  #271 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #271 (line in Coconut source)
    if not TYPE_CHECKING:  #271 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #271 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #271 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #271 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #271 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, op,) = _coconut.data_field_getters(2)  #271 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #271 (line in Coconut source)

    @_coconut_tco  #278 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #278 (line in Coconut source)
        return _coconut_tail_call_of(_resolve_chain)(self, example)  #278 (line in Coconut source)


    @_coconut_tco  #280 (line in Coconut source)
    def resolve_with(self, inner: T.Any, example: T.Any) -> T.Any:  #280 (line in Coconut source)
        return _coconut_tail_call_of(self.op)(inner)  #280 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #282 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #283 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #285 (line in Coconut source)
        return DeferredBind(self, func)  #286 (line in Coconut source)


    def __repr__(self) -> str:  #288 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #288 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner', 'op'))  #288 (line in Coconut source)

class DeferredBind(_coconut.collections.namedtuple("DeferredBind", ('inner', 'func')), Polymorphic):  #291 (line in Coconut source)
    """
    Like Deferred, for bind: what func returns is resolved at the same type
    as inner, so it's clear by then that it's in that monad.
    """  #295 (line in Coconut source)

    __slots__ = ()  #291 (line in Coconut source)
    _coconut_is_data = True  #291 (line in Coconut source)
    __match_args__ = ('inner', 'func')  #291 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #291 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #291 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #291 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #291 (line in Coconut source)
    def __eq__(self, other):  #291 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #291 (line in Coconut source)
    def __hash__(self):  #291 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #291 (line in Coconut source)
    if not TYPE_CHECKING:  #291 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #291 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #291 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #291 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #291 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, func,) = _coconut.data_field_getters(2)  #291 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #291 (line in Coconut source)

    @_coconut_tco  #297 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #297 (line in Coconut source)
        return _coconut_tail_call_of(_resolve_chain)(self, example)  #297 (line in Coconut source)


    @_coconut_tco  #299 (line in Coconut source)
    def resolve_with(self, inner: T.Any, example: T.Any) -> T.Any:  #299 (line in Coconut source)
        return _coconut_tail_call_of((bind))(inner, (_coconut_base_compose(self.func, (_coconut_complex_partial(asTypeOf, {1: example}, 2, ()), 0, False))))  #300 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #302 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #303 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #305 (line in Coconut source)
        return DeferredBind(self, func)  #306 (line in Coconut source)


    def __repr__(self) -> str:  #308 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #308 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner', 'func'))  #308 (line in Coconut source)

def _resolve_chain(x: T.Any, example: T.Any) -> T.Any:  #311 (line in Coconut source)
    """
    Resolves what the innermost of some Deferreds is about, and then does what
    each of them is for: mapM makes as many as there are elements, so they
    can't resolve each other.
    """  #316 (line in Coconut source)
    links = (  #317 (line in Coconut source)
        (list)(  #321 (line in Coconut source)
        (takewhile)(_coconut_complex_partial(isinstance, {1: (Deferred, DeferredBind)}, 2, ()),  #320 (line in Coconut source)
        (iterate)(((lambda _coconut_obj: _coconut_obj.inner) if TYPE_CHECKING else _coconut.operator.attrgetter("inner")), x))))  #319 (line in Coconut source)
    return reduce(  #323 (line in Coconut source)
        lambda inner, link: (asTypeOf)(link.resolve_with(inner, example), example),  #324 (line in Coconut source)
        reversed(links),  #325 (line in Coconut source)
        (asTypeOf)(links[-1].inner, example))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve_chain)  #311 (line in Coconut source)


class ByType(_coconut.collections.namedtuple("ByType", ('name', 'at')), Polymorphic):  #330 (line in Coconut source)
    """
    A class method's result before its type is known, for methods that the
    prelude looks up with a function: at(example) gives it at a type.
    """  #334 (line in Coconut source)

    __slots__ = ()  #330 (line in Coconut source)
    _coconut_is_data = True  #330 (line in Coconut source)
    __match_args__ = ('name', 'at')  #330 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #330 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #330 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #330 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #330 (line in Coconut source)
    def __eq__(self, other):  #330 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #330 (line in Coconut source)
    def __hash__(self):  #330 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #330 (line in Coconut source)
    if not TYPE_CHECKING:  #330 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #330 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #330 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #330 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #330 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, at,) = _coconut.data_field_getters(2)  #330 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #330 (line in Coconut source)

    @_coconut_tco  #336 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #336 (line in Coconut source)
        return _coconut_tail_call_of(self.at)(example)  #337 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #339 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #340 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #342 (line in Coconut source)
        return DeferredBind(self, func)  #343 (line in Coconut source)


    def __repr__(self) -> str:  #345 (line in Coconut source)
        return f"<{self.name}>"  #345 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'at'))  #345 (line in Coconut source)

class Lift(_coconut.collections.namedtuple("Lift", ('m',)), Polymorphic):  #348 (line in Coconut source)
    """
    lift(m) before it knows what monad transformer it's lifting into;
    resolved using the __lift__ method (see asTypeOf)
    """  #352 (line in Coconut source)

    __slots__ = ()  #348 (line in Coconut source)
    _coconut_is_data = True  #348 (line in Coconut source)
    __match_args__ = ('m',)  #348 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #348 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #348 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #348 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #348 (line in Coconut source)
    def __eq__(self, other):  #348 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #348 (line in Coconut source)
    def __hash__(self):  #348 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #348 (line in Coconut source)
    if not TYPE_CHECKING:  #348 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #348 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #348 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #348 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #348 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #348 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #348 (line in Coconut source)

    @_coconut_tco  #354 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #354 (line in Coconut source)
        if (defines)(example, "__lift__"):  #356 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__lift__"))(self.m)  #355 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadTrans", example)  #357 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #360 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #361 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #363 (line in Coconut source)
        return DeferredBind(self, func)  #364 (line in Coconut source)


    def __repr__(self) -> str:  #366 (line in Coconut source)
        return "lift(" + repr(self.m) + ")"  #366 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m',))  #366 (line in Coconut source)

class LiftIO(_coconut.collections.namedtuple("LiftIO", ('io',)), Polymorphic):  #369 (line in Coconut source)
    """
    liftIO(io) before it knows what monad it's lifting into;
    resolved using the __liftIO__ method (see asTypeOf)
    """  #373 (line in Coconut source)

    __slots__ = ()  #369 (line in Coconut source)
    _coconut_is_data = True  #369 (line in Coconut source)
    __match_args__ = ('io',)  #369 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #369 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #369 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #369 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #369 (line in Coconut source)
    def __eq__(self, other):  #369 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #369 (line in Coconut source)
    def __hash__(self):  #369 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #369 (line in Coconut source)
    if not TYPE_CHECKING:  #369 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #369 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #369 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #369 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #369 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (io,) = _coconut.data_field_getters(1)  #369 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #369 (line in Coconut source)

    @_coconut_tco  #375 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #375 (line in Coconut source)
        if (defines)(example, "__liftIO__"):  #377 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__liftIO__"))(self.io)  #376 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadIO", example)  #378 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #381 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #382 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #384 (line in Coconut source)
        return DeferredBind(self, func)  #385 (line in Coconut source)


    def __repr__(self) -> str:  #387 (line in Coconut source)
        return "liftIO(" + repr(self.io) + ")"  #387 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('io',))  #387 (line in Coconut source)

def lift(m: T.Any) -> T.Any:  #390 (line in Coconut source)
    """
    lift :: (MonadTrans t, Monad m) => m a -> t m a
    -- lift is overridden by the static __lift__ method of monad transformers
    """  #394 (line in Coconut source)
    return Lift(m)  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift)  #390 (line in Coconut source)


def liftIO(io: T.Any) -> T.Any:  #398 (line in Coconut source)
    """
    liftIO :: MonadIO m => IO a -> m a
    -- liftIO is overridden by the static __liftIO__ method (which IO and
    --  the monad transformers define)
    """  #403 (line in Coconut source)
    return LiftIO(io)  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIO)  #398 (line in Coconut source)


class Mempty(_coconut.collections.namedtuple("Mempty", ()), Polymorphic):  #407 (line in Coconut source)
    """
    mempty before it knows what Monoid it's in;
    resolved using the __mempty__ method (see asTypeOf)
    """  #411 (line in Coconut source)

    __slots__ = ()  #407 (line in Coconut source)
    _coconut_is_data = True  #407 (line in Coconut source)
    __match_args__ = ()  #407 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #407 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #407 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #407 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #407 (line in Coconut source)
    def __eq__(self, other):  #407 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #407 (line in Coconut source)
    def __hash__(self):  #407 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #407 (line in Coconut source)
    if not TYPE_CHECKING:  #407 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #407 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #407 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #407 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #407 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #407 (line in Coconut source)

    @_coconut_tco  #413 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #413 (line in Coconut source)
        return _coconut_tail_call_of(mempty_as)(example)  #414 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> T.Any:  #416 (line in Coconut source)
        return other  #416 (line in Coconut source)


    def __repr__(self) -> str:  #418 (line in Coconut source)
        return "mempty"  #418 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #418 (line in Coconut source)

class Empty(_coconut.collections.namedtuple("Empty", ()), Polymorphic):  #421 (line in Coconut source)
    """
    empty before it knows what Alternative it's in;
    resolved using the __empty__ method (see asTypeOf)
    """  #425 (line in Coconut source)

    __slots__ = ()  #421 (line in Coconut source)
    _coconut_is_data = True  #421 (line in Coconut source)
    __match_args__ = ()  #421 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #421 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #421 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #421 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #421 (line in Coconut source)
    def __eq__(self, other):  #421 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #421 (line in Coconut source)
    def __hash__(self):  #421 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #421 (line in Coconut source)
    if not TYPE_CHECKING:  #421 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #421 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #421 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #421 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #421 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #421 (line in Coconut source)

    @_coconut_tco  #427 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #427 (line in Coconut source)
        return _coconut_tail_call_of(empty_as)(example)  #428 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #430 (line in Coconut source)
        return self  #430 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #432 (line in Coconut source)
        return self  #432 (line in Coconut source)


    def __alt__(self, other: T.Any) -> T.Any:  #434 (line in Coconut source)
        return other  #434 (line in Coconut source)


    def __repr__(self) -> str:  #436 (line in Coconut source)
        return "empty"  #436 (line in Coconut source)


    #: mempty :: Monoid a => a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #436 (line in Coconut source)

mempty: T.Any = Mempty()  #440 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #440 (line in Coconut source)

#: empty :: Alternative f => f a
empty: T.Any = Empty()  #443 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #443 (line in Coconut source)


def pure(x: T.Any) -> T.Any:  #446 (line in Coconut source)
    """
    pure :: Applicative f => a -> f a
    -- pure is overridden by the __pure__ method;
    --  until it meets a value of a concrete Applicative,
    --  pure(x) is a placeholder that acts like any Applicative
    """  #452 (line in Coconut source)
    return Pure(x)  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure)  #446 (line in Coconut source)


return_ = pure  #456 (line in Coconut source)


def fail(msg: str) -> T.Any:  #459 (line in Coconut source)
    """
    fail :: MonadFail m => String -> m a
    -- fail is overridden by the __fail__ method
    """  #463 (line in Coconut source)
    return Fail(msg)  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail)  #459 (line in Coconut source)


_RESOLUTION_LIMIT = 8  #467 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #470 (line in Coconut source)

@_coconut_tco  #475 (line in Coconut source)
def asTypeOf(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #470 (line in Coconut source)
    """
    asTypeOf :: a -> a -> a
    -- asTypeOf(x, y) is x, but with the placeholders pure(...), fail(...),
    --  mempty, and empty resolved to the type of y
    """  #475 (line in Coconut source)
    if (isinstance)(x, (Polymorphic, Generalizable)):  #476 (line in Coconut source)
        return _coconut_tail_call_of(_resolve)(x, y)  #477 (line in Coconut source)
    return x  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTypeOf)  #470 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def _resolve(x: T.Any, y: T.Any, depth: int=0) -> T.Any:  #481 (line in Coconut source)
    while True:  #481 (line in Coconut source)
        if (  #482 (line in Coconut source)
            depth < _RESOLUTION_LIMIT  #483 (line in Coconut source)
            and (isinstance)(x, Polymorphic) and  #484 (line in Coconut source)
            not (isinstance)(y, Polymorphic)):  #485 (line in Coconut source)
            try:  #487 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #487 (line in Coconut source)
            except _coconut.NameError:  #487 (line in Coconut source)
                _coconut_tre_check_0 = False  #487 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #487 (line in Coconut source)
                (x, y, depth,) = (x.resolve_as(y), y, depth + 1,)  #487 (line in Coconut source)
                continue  #487 (line in Coconut source)
            else:  #487 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.resolve_as(y), y, depth + 1)  #487 (line in Coconut source)

        if (  #488 (line in Coconut source)
            (isinstance)(x, Generalizable) and  #489 (line in Coconut source)
            not (isinstance)(y, type(x)) and  #490 (line in Coconut source)
            ((defines)(y, "__lift__") or (defines)(y, x._primitive))):  #491 (line in Coconut source)
            try:  #493 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #493 (line in Coconut source)
            except _coconut.NameError:  #493 (line in Coconut source)
                _coconut_tre_check_0 = False  #493 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #493 (line in Coconut source)
                (x, y, depth,) = (x.generalize(), y, depth,)  #493 (line in Coconut source)
                continue  #493 (line in Coconut source)
            else:  #493 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.generalize(), y, depth)  #493 (line in Coconut source)

        return x  #494 (line in Coconut source)
        return None  #481 (line in Coconut source)


_coconut_recursive_func_0 = _resolve  #481 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve)  #481 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #497 (line in Coconut source)

def asActionOf(x: _coconut_typevar_A_2, example: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #497 (line in Coconut source)
    """asTypeOf, for running actions, where it's a mistake if x turns out to be something else."""  #498 (line in Coconut source)
    resolved = (asTypeOf)(x, example)  #499 (line in Coconut source)
    if (isinstance)(resolved, type(example)):  #500 (line in Coconut source)
        return resolved  #501 (line in Coconut source)
    hint = (  #502 (line in Coconut source)
        "an action of the monad inside a transformer needs lift or liftIO"  #503 (line in Coconut source)
        if (defines)(resolved, "__bind__")  #504 (line in Coconut source)
        else (  #505 (line in Coconut source)
            "to make a plain value into an action, use pure(value); if it's the result of an await, await binds "  #506 (line in Coconut source)
            + "tighter than any operator, so put parentheses around all of the action, as in await (m `catch` f)"))  #507 (line in Coconut source)
    raise TypeError(  #510 (line in Coconut source)
        f"expected an action of {type(example).__name__}, but got {resolved!r} ({hint})")  #511 (line in Coconut source)


# Functor:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asActionOf)  #497 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #518 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #518 (line in Coconut source)
class SupportsFmap(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #518 (line in Coconut source)
    """Anything with an __fmap__ method."""  #519 (line in Coconut source)
    def __fmap__(self, func: _coconut_typevar_F_0, /) -> _coconut_typevar_R_0:  #520 (line in Coconut source)
        return bot  #520 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #520 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #520 (line in Coconut source)

if TYPE_CHECKING:  #523 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #523 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #523 (line in Coconut source)
    _coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #523 (line in Coconut source)
    _coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #523 (line in Coconut source)
    @_coconut.typing.overload  #523 (line in Coconut source)
    @_coconut_tco  #523 (line in Coconut source)
    def fmap(func: _coconut_typevar_F_1, obj: SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #523 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #523 (line in Coconut source)

        # (for a func like Just whose own type variables pyright can't solve in the overload above)
        if _coconut.bool():  #538 (line in Coconut source)
            raise _coconut.NotImplementedError  #538 (line in Coconut source)
        if _coconut.bool():  #539 (line in Coconut source)
            _coconut_case_obj_0 = _coconut_sentinel  #539 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #539 (line in Coconut source)
                raise _coconut.NotImplementedError  #539 (line in Coconut source)
        if _coconut.bool():  #542 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut_case_obj_1 = _coconut_sentinel  #542 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #542 (line in Coconut source)
        _coconut_case_item_8 = obj  #543 (line in Coconut source)
        if _coconut.bool():  #543 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_sentinel  #543 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #546 (line in Coconut source)
        # (what a dict's keys(), values(), and items() give can't be made from anything else)
        _coconut_case_instance_0 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_0):  #548 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut_case_obj_3 = _coconut_sentinel  #548 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #548 (line in Coconut source)
        # (Coconut's fmap maps a Mapping's items and rebuilds it; Haskell's maps its values)
        _coconut_case_instance_1 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_1):  #550 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut_case_obj_4 = _coconut_sentinel  #550 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #553 (line in Coconut source)
                raise _coconut.NotImplementedError  #553 (line in Coconut source)
        raise _coconut.NotImplementedError  #555 (line in Coconut source)
    @_coconut.typing.overload  #523 (line in Coconut source)
    @_coconut_tco  #523 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #523 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #523 (line in Coconut source)

        if _coconut.bool():  #538 (line in Coconut source)
            raise _coconut.NotImplementedError  #538 (line in Coconut source)
        if _coconut.bool():  #539 (line in Coconut source)
            _coconut_case_obj_0 = _coconut_sentinel  #539 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #539 (line in Coconut source)
                raise _coconut.NotImplementedError  #539 (line in Coconut source)
        if _coconut.bool():  #542 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut_case_obj_1 = _coconut_sentinel  #542 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #542 (line in Coconut source)
        _coconut_case_item_9 = obj  #543 (line in Coconut source)
        if _coconut.bool():  #543 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_sentinel  #543 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #546 (line in Coconut source)

        _coconut_case_instance_2 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_2):  #548 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut_case_obj_3 = _coconut_sentinel  #548 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #548 (line in Coconut source)

        _coconut_case_instance_3 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_3):  #550 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut_case_obj_4 = _coconut_sentinel  #550 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #553 (line in Coconut source)
                raise _coconut.NotImplementedError  #553 (line in Coconut source)
        raise _coconut.NotImplementedError  #555 (line in Coconut source)
    @_coconut.typing.overload  #523 (line in Coconut source)
    @_coconut_tco  #523 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Sequence[_coconut_typevar_A_3]) -> _coconut.typing.Sequence[_coconut_typevar_B_0]:  #523 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #523 (line in Coconut source)

        if _coconut.bool():  #538 (line in Coconut source)
            raise _coconut.NotImplementedError  #538 (line in Coconut source)
        if _coconut.bool():  #539 (line in Coconut source)
            _coconut_case_obj_0 = obj  #539 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #539 (line in Coconut source)
                raise _coconut.NotImplementedError  #539 (line in Coconut source)
        if _coconut.bool():  #542 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut_case_obj_1 = obj  #542 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #542 (line in Coconut source)
        _coconut_case_item_10 = obj  #543 (line in Coconut source)
        if _coconut.bool():  #543 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_case_item_10  #546 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #546 (line in Coconut source)

        _coconut_case_instance_4 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_4):  #548 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut_case_obj_3 = obj  #548 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #548 (line in Coconut source)

        _coconut_case_instance_5 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_5):  #550 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut_case_obj_4 = obj  #553 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #553 (line in Coconut source)
                raise _coconut.NotImplementedError  #553 (line in Coconut source)
        raise _coconut.NotImplementedError  #555 (line in Coconut source)
    @_coconut.typing.overload  #523 (line in Coconut source)
    @_coconut_tco  #523 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[str], str], obj: str) -> str:  #523 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #523 (line in Coconut source)

        if _coconut.bool():  #538 (line in Coconut source)
            raise _coconut.NotImplementedError  #538 (line in Coconut source)
        if _coconut.bool():  #539 (line in Coconut source)
            _coconut_case_obj_0 = obj  #539 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #539 (line in Coconut source)
                raise _coconut.NotImplementedError  #539 (line in Coconut source)
        if _coconut.bool():  #542 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut_case_obj_1 = obj  #542 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #542 (line in Coconut source)
        _coconut_case_item_11 = obj  #543 (line in Coconut source)
        if _coconut.bool():  #543 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_case_item_11  #546 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #546 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_6):  #548 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut_case_obj_3 = obj  #548 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #548 (line in Coconut source)

        _coconut_case_instance_7 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_7):  #550 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut_case_obj_4 = obj  #553 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #553 (line in Coconut source)
                raise _coconut.NotImplementedError  #553 (line in Coconut source)
        raise _coconut.NotImplementedError  #555 (line in Coconut source)
    @_coconut.typing.overload  #523 (line in Coconut source)
    @_coconut_tco  #523 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: T.Tuple[_coconut_typevar_A_3, ...]) -> T.Tuple[_coconut_typevar_B_0, ...]:  #523 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #523 (line in Coconut source)

        if _coconut.bool():  #538 (line in Coconut source)
            raise _coconut.NotImplementedError  #538 (line in Coconut source)
        if _coconut.bool():  #539 (line in Coconut source)
            _coconut_case_obj_0 = _coconut_sentinel  #539 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #539 (line in Coconut source)
                raise _coconut.NotImplementedError  #539 (line in Coconut source)
        if _coconut.bool():  #542 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut_case_obj_1 = _coconut_sentinel  #542 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #542 (line in Coconut source)
        _coconut_case_item_12 = obj  #543 (line in Coconut source)
        if _coconut.bool():  #543 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_sentinel  #543 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #546 (line in Coconut source)

        _coconut_case_instance_8 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_8):  #548 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut_case_obj_3 = _coconut_sentinel  #548 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #548 (line in Coconut source)

        _coconut_case_instance_9 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_9):  #550 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut_case_obj_4 = _coconut_sentinel  #550 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #553 (line in Coconut source)
                raise _coconut.NotImplementedError  #553 (line in Coconut source)
        raise _coconut.NotImplementedError  #555 (line in Coconut source)
    @_coconut.typing.overload  #523 (line in Coconut source)
    @_coconut_tco  #523 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #523 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #523 (line in Coconut source)

        if _coconut.bool():  #538 (line in Coconut source)
            raise _coconut.NotImplementedError  #538 (line in Coconut source)
        if _coconut.bool():  #539 (line in Coconut source)
            _coconut_case_obj_0 = obj  #539 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #539 (line in Coconut source)
                raise _coconut.NotImplementedError  #539 (line in Coconut source)
        if _coconut.bool():  #542 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut_case_obj_1 = obj  #542 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #542 (line in Coconut source)
        _coconut_case_item_13 = obj  #543 (line in Coconut source)
        if _coconut.bool():  #543 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_case_item_13  #546 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #546 (line in Coconut source)

        _coconut_case_instance_10 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_10):  #548 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut_case_obj_3 = obj  #548 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #548 (line in Coconut source)

        _coconut_case_instance_11 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_11):  #550 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut_case_obj_4 = obj  #553 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #553 (line in Coconut source)
                raise _coconut.NotImplementedError  #553 (line in Coconut source)
        raise _coconut.NotImplementedError  #555 (line in Coconut source)
    @_coconut.typing.overload  #523 (line in Coconut source)
    @_coconut_tco  #523 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Callable[..., _coconut_typevar_A_3]) -> _coconut.typing.Callable[..., _coconut_typevar_B_0]:  #523 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #523 (line in Coconut source)

        if _coconut.bool():  #538 (line in Coconut source)
            raise _coconut.NotImplementedError  #538 (line in Coconut source)
        if _coconut.bool():  #539 (line in Coconut source)
            _coconut_case_obj_0 = obj  #539 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #539 (line in Coconut source)
                raise _coconut.NotImplementedError  #539 (line in Coconut source)
        if _coconut.bool():  #542 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut_case_obj_1 = obj  #542 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #542 (line in Coconut source)
        _coconut_case_item_14 = obj  #543 (line in Coconut source)
        if _coconut.bool():  #543 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_case_item_14  #546 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #546 (line in Coconut source)

        _coconut_case_instance_12 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_12):  #548 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut_case_obj_3 = obj  #548 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #548 (line in Coconut source)

        _coconut_case_instance_13 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_13):  #550 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut_case_obj_4 = obj  #553 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #553 (line in Coconut source)
                raise _coconut.NotImplementedError  #553 (line in Coconut source)
        raise _coconut.NotImplementedError  #555 (line in Coconut source)
    @_coconut.typing.overload  #523 (line in Coconut source)
    @_coconut_tco  #523 (line in Coconut source)
    def fmap(func: T.Any, obj: T.Any) -> T.Any:  #523 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #523 (line in Coconut source)

        _coconut_case_item_15 = obj  #538 (line in Coconut source)
        if _coconut.bool():  #538 (line in Coconut source)
            raise _coconut.NotImplementedError  #538 (line in Coconut source)
        _coconut_case_item_16 = obj  #539 (line in Coconut source)
        if _coconut.bool():  #539 (line in Coconut source)
            _coconut_case_obj_0 = _coconut_sentinel  #539 (line in Coconut source)
            _coconut_case_func_0 = func  #539 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #539 (line in Coconut source)
                raise _coconut.NotImplementedError  #539 (line in Coconut source)
        _coconut_case_item_17 = obj  #542 (line in Coconut source)
        if _coconut.bool():  #542 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
            _coconut_case_obj_1 = _coconut_sentinel  #542 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #542 (line in Coconut source)
        _coconut_case_item_18 = obj  #543 (line in Coconut source)
        if _coconut.bool():  #543 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_sentinel  #543 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #546 (line in Coconut source)

        _coconut_case_instance_14 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_14):  #548 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            _coconut_case_obj_3 = _coconut_sentinel  #548 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #548 (line in Coconut source)

        _coconut_case_item_19 = obj  #550 (line in Coconut source)
        _coconut_case_instance_15 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
        if _coconut.bool():  #550 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #550 (line in Coconut source)
            _coconut_case_obj_4 = _coconut_sentinel  #550 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_19, _coconut_case_instance_15)  #553 (line in Coconut source)
            _coconut_case_func_1 = func  #553 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #553 (line in Coconut source)
                raise _coconut.NotImplementedError  #553 (line in Coconut source)
        raise _coconut.NotImplementedError  #555 (line in Coconut source)
    @_coconut_tco  #523 (line in Coconut source)
    def fmap(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #523 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #523 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #523 (line in Coconut source)
else:  #523 (line in Coconut source)
    @_coconut_tco  #523 (line in Coconut source)
    @_coconut_match_params(('0 func, obj', '1 _coconut_match_arg_0, obj'))  #523 (line in Coconut source)
    def fmap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #523 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #523 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #523 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #523 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #523 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #523 (line in Coconut source)
        if not _coconut_match_check_5:  #538 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #538 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #538 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #538 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #538 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_41  #538 (line in Coconut source)
                if (declares)(_coconut_match_temp_42, "__fmap__"):  #538 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_42  #538 (line in Coconut source)
                    if not _coconut_match_kwargs:  #538 (line in Coconut source)
                        _coconut_match_check_5 = True  #538 (line in Coconut source)
            if _coconut_match_check_5:  #538 (line in Coconut source)
                func = _coconut_match_set_name_func  #538 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #538 (line in Coconut source)

                return _coconut_tail_call_of(method(obj, "__fmap__"))(func)  #538 (line in Coconut source)

        if not _coconut_match_check_5:  #539 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #539 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #539 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #539 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #539 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_43  #539 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_44):  #539 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_44  #539 (line in Coconut source)
                    if not _coconut_match_kwargs:  #539 (line in Coconut source)
                        _coconut_match_check_5 = True  #539 (line in Coconut source)
            if _coconut_match_check_5:  #539 (line in Coconut source)
                func = _coconut_match_set_name_func  #539 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #539 (line in Coconut source)
                if not (defines)(obj, "__fmap__"):  #539 (line in Coconut source)
                    # (a String is a list of Chars, so this gives back a str only for Char results,
                    return _coconut_forward_compose(obj, func)  #539 (line in Coconut source)

                #  where Coconut's fmap would join longer strs or raise on anything else)
                else:  #539 (line in Coconut source)
                    _coconut_match_check_5 = False  #539 (line in Coconut source)

        if not _coconut_match_check_5:  #542 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #542 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #542 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #542 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #542 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_45  #542 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_46, (str, bytes, bytearray)):  #542 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_46  #542 (line in Coconut source)
                    if not _coconut_match_kwargs:  #542 (line in Coconut source)
                        _coconut_match_check_5 = True  #542 (line in Coconut source)
            if _coconut_match_check_5:  #542 (line in Coconut source)
                func = _coconut_match_set_name_func  #542 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #542 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(obj, map(func, obj))  #542 (line in Coconut source)

        if not _coconut_match_check_5:  #543 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #543 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #543 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #543 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_47  #543 (line in Coconut source)
                if not _coconut_match_kwargs:  #543 (line in Coconut source)
                    _coconut_match_check_5 = True  #543 (line in Coconut source)
            if _coconut_match_check_5:  #543 (line in Coconut source)
                _coconut_match_check_5 = False  #543 (line in Coconut source)
                if not _coconut_match_check_5:  #543 (line in Coconut source)
                    if _coconut_match_temp_47 is None:  #543 (line in Coconut source)
                        _coconut_match_check_5 = True  #543 (line in Coconut source)

                if not _coconut_match_check_5:  #543 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_47, (int, float, complex)):  #543 (line in Coconut source)
                        _coconut_match_check_5 = True  #543 (line in Coconut source)

            if _coconut_match_check_5:  #543 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #543 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Functor", obj)  #546 (line in Coconut source)


        if not _coconut_match_check_5:  #548 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #548 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #548 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #548 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #548 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_48  #548 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_49, _MappingView):  #548 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_49  #548 (line in Coconut source)
                    if not _coconut_match_kwargs:  #548 (line in Coconut source)
                        _coconut_match_check_5 = True  #548 (line in Coconut source)
            if _coconut_match_check_5:  #548 (line in Coconut source)
                func = _coconut_match_set_name_func  #548 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #548 (line in Coconut source)

                return list(map(func, obj))  #548 (line in Coconut source)


        if not _coconut_match_check_5:  #550 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #550 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #550 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #550 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #550 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_50  #550 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_51, _Mapping):  #550 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_51  #550 (line in Coconut source)
                    if not _coconut_match_kwargs:  #550 (line in Coconut source)
                        _coconut_match_check_5 = True  #550 (line in Coconut source)
            if _coconut_match_check_5:  #550 (line in Coconut source)
                func = _coconut_match_set_name_func  #550 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #550 (line in Coconut source)
                if not (defines)(obj, "__fmap__"):  #553 (line in Coconut source)

                    if TYPE_CHECKING:  #550 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #554 (line in Coconut source)
                    else:  #550 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #550 (line in Coconut source)
                        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #550 (line in Coconut source)
                            if TYPE_CHECKING:  #550 (line in Coconut source)
                                _coconut_match_set_name_k = _coconut_sentinel  #550 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_sentinel  #550 (line in Coconut source)
                                k = _coconut_sentinel  #550 (line in Coconut source)
                                v = _coconut_sentinel  #550 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #554 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #550 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #550 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((k, v))', _coconut_match_args, _coconut_match_kwargs)  #550 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut_match_args[0]  #550 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_52) == 2)):  #550 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((k, v))', _coconut_match_args, _coconut_match_kwargs)  #550 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_52[0]  #550 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_52[1]  #550 (line in Coconut source)
                            if _coconut_match_kwargs:  #550 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((k, v))', _coconut_match_args, _coconut_match_kwargs)  #550 (line in Coconut source)
                            k = _coconut_match_set_name_k  #550 (line in Coconut source)
                            v = _coconut_match_set_name_v  #550 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #550 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((k, v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #550 (line in Coconut source)
                            return (k, func(v))  #554 (line in Coconut source)

                    return _coconut_tail_call_of(_builtin_fmap)((((lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), obj)  #554 (line in Coconut source)
                else:  #550 (line in Coconut source)
                    _coconut_match_check_5 = False  #550 (line in Coconut source)

        if not _coconut_match_check_5:  #555 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #555 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #555 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #555 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #555 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_53  #555 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_54  #555 (line in Coconut source)
                if not _coconut_match_kwargs:  #555 (line in Coconut source)
                    _coconut_match_check_5 = True  #555 (line in Coconut source)
            if _coconut_match_check_5:  #555 (line in Coconut source)
                func = _coconut_match_set_name_func  #555 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #555 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_fmap)(func, obj)  #555 (line in Coconut source)



        if _coconut_match_check_5 is False:  #523 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\fmap[A, B, R, F]', _coconut_match_args, _coconut_match_kwargs)  #523 (line in Coconut source)




@_coconut_tco  #558 (line in Coconut source)
def fmapConst(x: T.Any, obj: T.Any) -> T.Any:  #558 (line in Coconut source)
    """
    fmapConst :: Functor f => a -> f b -> f a
    fmapConst = (<$)
    """  #562 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(x), obj)  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConst)  #558 (line in Coconut source)


@_coconut_tco  #566 (line in Coconut source)
def fmapFlipped(obj: T.Any, func: T.Any) -> T.Any:  #566 (line in Coconut source)
    """
    import Data.Functor
    fmapFlipped :: Functor f => f a -> (a -> b) -> f b
    fmapFlipped = (<&>)
    """  #571 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, obj)  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapFlipped)  #566 (line in Coconut source)


@_coconut_tco  #575 (line in Coconut source)
def fmapConstFlipped(obj: T.Any, x: T.Any) -> T.Any:  #575 (line in Coconut source)
    """
    import Data.Functor
    fmapConstFlipped :: Functor f => f a -> b -> f b
    fmapConstFlipped = ($>)
    """  #580 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)(x, obj)  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConstFlipped)  #575 (line in Coconut source)


@_coconut_tco  #584 (line in Coconut source)
def void(obj: T.Any) -> T.Any:  #584 (line in Coconut source)
    """
    import Data.Functor
    void :: Functor f => f a -> f ()
    """  #588 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)((), obj)  #589 (line in Coconut source)


# Applicative:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(void)  #584 (line in Coconut source)


@_coconut_tco  #595 (line in Coconut source)
def ap(fs: T.Any, xs: T.Any) -> T.Any:  #595 (line in Coconut source)
    """
    ap :: Applicative f => f (a -> b) -> f a -> f b
    ap = (<*>)
    -- ap is overridden by the __ap__ method;
    --  the default implementation uses bind and fmap
    """  #601 (line in Coconut source)
    if (isinstance)(fs, Generalizable) and (defines)(fs, "__ap__"):  #602 (line in Coconut source)
        return _coconut_tail_call_of(method(fs, "__ap__"))(xs)  #603 (line in Coconut source)
    if (isinstance)(fs, Generalizable) or (isinstance)(xs, Generalizable):  #604 (line in Coconut source)
        # (a placeholder shouldn't resolve to these, since the result might be in a transformer)
        return _coconut_tail_call_of((bind))(fs, (lambda f: fmap(f, xs)))  #606 (line in Coconut source)
    resolved_fs = (asTypeOf)(fs, xs)  #607 (line in Coconut source)
    resolved_xs = (asTypeOf)(xs, resolved_fs)  #608 (line in Coconut source)
    if (defines)(resolved_fs, "__ap__"):  #609 (line in Coconut source)
        return _coconut_tail_call_of(method(resolved_fs, "__ap__"))(resolved_xs)  #610 (line in Coconut source)
    return _coconut_tail_call_of((bind))(resolved_fs, (lambda f: fmap(f, resolved_xs)))  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap)  #595 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #614 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #614 (line in Coconut source)

@_coconut_tco  #617 (line in Coconut source)
def liftA(func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_1], xs: T.Any) -> T.Any:  #614 (line in Coconut source)
    """
    liftA :: Applicative f => (a -> b) -> f a -> f b
    """  #617 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, xs)  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA)  #614 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #621 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #621 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #621 (line in Coconut source)

@_coconut_tco  #625 (line in Coconut source)
def liftA2(func: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_B_2], _coconut_typevar_C_0], xs: T.Any, ys: T.Any) -> T.Any:  #621 (line in Coconut source)
    """
    liftA2 :: Applicative f => (a -> b -> c) -> f a -> f b -> f c
    -- func should be a two-argument (uncurried) function
    """  #625 (line in Coconut source)
    return _coconut_tail_call_of((ap))(fmap(_coconut_partial(_coconut_partial, func), xs), ys)  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2)  #621 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #629 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #629 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #629 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #629 (line in Coconut source)

@_coconut_tco  #632 (line in Coconut source)
def liftA3(func: _coconut.typing.Callable[[_coconut_typevar_A_6, _coconut_typevar_B_3, _coconut_typevar_C_1], _coconut_typevar_D_0], xs: T.Any, ys: T.Any, zs: T.Any) -> T.Any:  #629 (line in Coconut source)
    """
    liftA3 :: Applicative f => (a -> b -> c -> d) -> f a -> f b -> f c -> f d
    """  #632 (line in Coconut source)
    return _coconut_tail_call_of((ap))((ap)(fmap(lambda x: lambda y: lambda z: func(x, y, z), xs), ys), zs)  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA3)  #629 (line in Coconut source)


@_coconut_tco  #636 (line in Coconut source)
def seqAr(xs: T.Any, ys: T.Any) -> T.Any:  #636 (line in Coconut source)
    """
    seqAr :: Applicative f => f a -> f b -> f b
    seqAr = (*>)
    """  #640 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda _, y: y, xs, ys)  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAr)  #636 (line in Coconut source)


@_coconut_tco  #644 (line in Coconut source)
def seqAl(xs: T.Any, ys: T.Any) -> T.Any:  #644 (line in Coconut source)
    """
    seqAl :: Applicative f => f a -> f b -> f a
    seqAl = (<*)
    """  #648 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda x, _: x, xs, ys)  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAl)  #644 (line in Coconut source)


@_coconut_tco  #652 (line in Coconut source)
def _apply_to(x: T.Any, f: T.Any) -> T.Any:  #652 (line in Coconut source)
    return _coconut_tail_call_of(f)(x)  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_to)  #652 (line in Coconut source)


@_coconut_tco  #655 (line in Coconut source)
def apFlipped(xs: T.Any, fs: T.Any) -> T.Any:  #655 (line in Coconut source)
    """
    apFlipped :: Applicative f => f a -> f (a -> b) -> f b
    apFlipped = (<**>)
    """  #659 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(_apply_to, xs, fs)  #660 (line in Coconut source)


# Monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apFlipped)  #655 (line in Coconut source)


_coconut_typevar_F_2 = _coconut.typing.TypeVar("_coconut_typevar_F_2", infer_variance=True)  #666 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #666 (line in Coconut source)
class SupportsBind(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_2, _coconut_typevar_R_2]):  #666 (line in Coconut source)
    """Anything with a __bind__ method."""  #667 (line in Coconut source)
    def __bind__(self, func: _coconut_typevar_F_2, /) -> _coconut_typevar_R_2:  #668 (line in Coconut source)
        return bot  #668 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #668 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #668 (line in Coconut source)

def _flat_items(m: T.Any, func: T.Any) -> T.Iterator[T.Any]:  #671 (line in Coconut source)
    return (y for x in m for y in (_foldable_items)(((asTypeOf)(func(x), m))))  #672 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat_items)  #671 (line in Coconut source)


@_coconut_tco  #675 (line in Coconut source)
def _foldable_items(xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #675 (line in Coconut source)
    if (defines)(xs, "__toList__"):  #676 (line in Coconut source)
        return _coconut_tail_call_of(method(xs, "__toList__"))()  #676 (line in Coconut source)
    return xs  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldable_items)  #675 (line in Coconut source)


def _resolving(func: T.Any, m: T.Any) -> T.Any:  #679 (line in Coconut source)
    """func, with the placeholders that it returns resolved against m (a lambda is quicker to make than a composition)."""  #680 (line in Coconut source)
    return lambda x: (asTypeOf)(func(x), m)  #681 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolving)  #679 (line in Coconut source)


if TYPE_CHECKING:  #684 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #684 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #684 (line in Coconut source)
    _coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #684 (line in Coconut source)
    _coconut_typevar_F_3 = _coconut.typing.TypeVar("_coconut_typevar_F_3", infer_variance=True)  #684 (line in Coconut source)
    @_coconut.typing.overload  #684 (line in Coconut source)
    @_coconut_tco  #684 (line in Coconut source)
    def bind(m: SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], func: _coconut_typevar_F_3) -> _coconut_typevar_R_3:  #684 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #684 (line in Coconut source)

        _coconut_case_instance_16 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #696 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_16):  #696 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Polymorphic) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #696 (line in Coconut source)
            _coconut_case_m_0 = m  #699 (line in Coconut source)
            if (defines)(_coconut_case_m_0, "__bind__"):  #699 (line in Coconut source)
                raise _coconut.NotImplementedError  #699 (line in Coconut source)
        _coconut_case_instance_17 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_17):  #703 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut_case_m_1 = _coconut_sentinel  #703 (line in Coconut source)
            return _coconut_case_m_1.__bind__(func)  #703 (line in Coconut source)
        # (the other cases resolve func's placeholders, like pure(x), against m)
        if _coconut.bool():  #705 (line in Coconut source)
            raise _coconut.NotImplementedError  #705 (line in Coconut source)
        if _coconut.bool():  #706 (line in Coconut source)
            raise _coconut.NotImplementedError  #706 (line in Coconut source)
        if _coconut.bool():  #709 (line in Coconut source)
            raise _coconut.NotImplementedError  #709 (line in Coconut source)
        if _coconut.bool():  #710 (line in Coconut source)
            raise _coconut.NotImplementedError  #710 (line in Coconut source)
        _coconut_case_instance_18 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_18):  #711 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut_case_m_2 = _coconut_sentinel  #711 (line in Coconut source)
            return _flat_items(_coconut_case_m_2, func)  #711 (line in Coconut source)
        _coconut_case_instance_19 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_19):  #712 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut_case_m_3 = _coconut_sentinel  #712 (line in Coconut source)
            return rebuild(_coconut_case_m_3, _flat_items(_coconut_case_m_3, func))  #712 (line in Coconut source)
        raise _coconut.NotImplementedError  #713 (line in Coconut source)
    @_coconut.typing.overload  #684 (line in Coconut source)
    @_coconut_tco  #684 (line in Coconut source)
    def bind(m: _coconut.typing.Sequence[_coconut_typevar_A_7], func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut.typing.Sequence[_coconut_typevar_B_4]]) -> _coconut.typing.Sequence[_coconut_typevar_B_4]:  #684 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #684 (line in Coconut source)

        _coconut_case_instance_20 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #696 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_20):  #696 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Polymorphic) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #696 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #696 (line in Coconut source)
            _coconut_case_m_0 = m  #699 (line in Coconut source)
            if (defines)(_coconut_case_m_0, "__bind__"):  #699 (line in Coconut source)
                raise _coconut.NotImplementedError  #699 (line in Coconut source)
        _coconut_case_instance_21 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_21):  #703 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut_case_m_1 = m  #703 (line in Coconut source)
            return _coconut_case_m_1.__bind__(func)  #703 (line in Coconut source)

        if _coconut.bool():  #705 (line in Coconut source)
            raise _coconut.NotImplementedError  #705 (line in Coconut source)
        if _coconut.bool():  #706 (line in Coconut source)
            raise _coconut.NotImplementedError  #706 (line in Coconut source)
        if _coconut.bool():  #709 (line in Coconut source)
            raise _coconut.NotImplementedError  #709 (line in Coconut source)
        if _coconut.bool():  #710 (line in Coconut source)
            raise _coconut.NotImplementedError  #710 (line in Coconut source)
        _coconut_case_instance_22 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_22):  #711 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut_case_m_2 = m  #711 (line in Coconut source)
            return _flat_items(_coconut_case_m_2, func)  #711 (line in Coconut source)
        _coconut_case_instance_23 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_23):  #712 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut_case_m_3 = m  #712 (line in Coconut source)
            return rebuild(_coconut_case_m_3, _flat_items(_coconut_case_m_3, func))  #712 (line in Coconut source)
        raise _coconut.NotImplementedError  #713 (line in Coconut source)
    @_coconut.typing.overload  #684 (line in Coconut source)
    @_coconut_tco  #684 (line in Coconut source)
    def bind(m: T.Tuple[_coconut_typevar_A_7, ...], func: _coconut.typing.Callable[[_coconut_typevar_A_7], T.Tuple[_coconut_typevar_B_4, ...]]) -> T.Tuple[_coconut_typevar_B_4, ...]:  #684 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #684 (line in Coconut source)

        _coconut_case_instance_24 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #696 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_24):  #696 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Polymorphic) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #696 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #696 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #696 (line in Coconut source)
            _coconut_case_m_0 = m  #699 (line in Coconut source)
            if (defines)(_coconut_case_m_0, "__bind__"):  #699 (line in Coconut source)
                raise _coconut.NotImplementedError  #699 (line in Coconut source)
        _coconut_case_instance_25 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_25):  #703 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut_case_m_1 = _coconut_sentinel  #703 (line in Coconut source)
            return _coconut_case_m_1.__bind__(func)  #703 (line in Coconut source)

        if _coconut.bool():  #705 (line in Coconut source)
            raise _coconut.NotImplementedError  #705 (line in Coconut source)
        if _coconut.bool():  #706 (line in Coconut source)
            raise _coconut.NotImplementedError  #706 (line in Coconut source)
        if _coconut.bool():  #709 (line in Coconut source)
            raise _coconut.NotImplementedError  #709 (line in Coconut source)
        if _coconut.bool():  #710 (line in Coconut source)
            raise _coconut.NotImplementedError  #710 (line in Coconut source)
        _coconut_case_instance_26 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_26):  #711 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut_case_m_2 = _coconut_sentinel  #711 (line in Coconut source)
            return _flat_items(_coconut_case_m_2, func)  #711 (line in Coconut source)
        _coconut_case_instance_27 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_27):  #712 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut_case_m_3 = _coconut_sentinel  #712 (line in Coconut source)
            return rebuild(_coconut_case_m_3, _flat_items(_coconut_case_m_3, func))  #712 (line in Coconut source)
        raise _coconut.NotImplementedError  #713 (line in Coconut source)
    @_coconut.typing.overload  #684 (line in Coconut source)
    @_coconut_tco  #684 (line in Coconut source)
    def bind(m: T.Any, func: T.Any) -> T.Any:  #684 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #684 (line in Coconut source)

        _coconut_case_item_20 = m  #696 (line in Coconut source)
        _coconut_case_instance_28 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #696 (line in Coconut source)
        if _coconut.bool():  #696 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Polymorphic) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #696 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #696 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #696 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #696 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_20, _coconut_case_instance_28)  #699 (line in Coconut source)
            _coconut_case_m_0 = _coconut_case_item_20  #699 (line in Coconut source)
            _coconut_case_func_2 = func  #699 (line in Coconut source)
            if (defines)(_coconut_case_m_0, "__bind__"):  #699 (line in Coconut source)
                raise _coconut.NotImplementedError  #699 (line in Coconut source)
        _coconut_case_instance_29 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_29):  #703 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #703 (line in Coconut source)
            _coconut_case_m_1 = _coconut_sentinel  #703 (line in Coconut source)
            return _coconut_case_m_1.__bind__(func)  #703 (line in Coconut source)

        _coconut_case_item_21 = m  #705 (line in Coconut source)
        if _coconut.bool():  #705 (line in Coconut source)
            raise _coconut.NotImplementedError  #705 (line in Coconut source)
        _coconut_case_item_22 = m  #706 (line in Coconut source)
        if _coconut.bool():  #706 (line in Coconut source)
            raise _coconut.NotImplementedError  #706 (line in Coconut source)
        _coconut_case_item_23 = m  #709 (line in Coconut source)
        if _coconut.bool():  #709 (line in Coconut source)
            raise _coconut.NotImplementedError  #709 (line in Coconut source)
        _coconut_case_item_24 = m  #710 (line in Coconut source)
        if _coconut.bool():  #710 (line in Coconut source)
            raise _coconut.NotImplementedError  #710 (line in Coconut source)
        _coconut_case_instance_30 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_30):  #711 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #711 (line in Coconut source)
            _coconut_case_m_2 = _coconut_sentinel  #711 (line in Coconut source)
            return _flat_items(_coconut_case_m_2, func)  #711 (line in Coconut source)
        _coconut_case_instance_31 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_31):  #712 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
            _coconut_case_m_3 = _coconut_sentinel  #712 (line in Coconut source)
            return rebuild(_coconut_case_m_3, _flat_items(_coconut_case_m_3, func))  #712 (line in Coconut source)
        raise _coconut.NotImplementedError  #713 (line in Coconut source)
    @_coconut_tco  #684 (line in Coconut source)
    def bind(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #684 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #684 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #684 (line in Coconut source)
else:  #684 (line in Coconut source)
    @_coconut_tco  #684 (line in Coconut source)
    @_coconut_match_params('0 m, func')  #684 (line in Coconut source)
    def bind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #684 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #684 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #684 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #684 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #684 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #684 (line in Coconut source)
        if not _coconut_match_check_6:  #696 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #696 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #696 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #696 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #696 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_55, Polymorphic):  #696 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_55  #696 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_56  #696 (line in Coconut source)
                    if not _coconut_match_kwargs:  #696 (line in Coconut source)
                        _coconut_match_check_6 = True  #696 (line in Coconut source)
            if _coconut_match_check_6:  #696 (line in Coconut source)
                m = _coconut_match_set_name_m  #696 (line in Coconut source)
                func = _coconut_match_set_name_func  #696 (line in Coconut source)
                if (defines)(m, "__bind__"):  #699 (line in Coconut source)
                    # (these resolve func's placeholders themselves, since func might return an
                    return _coconut_tail_call_of(method(m, "__bind__"))(func)  #700 (line in Coconut source)

                #  action of a monad transformer)
                else:  #699 (line in Coconut source)
                    _coconut_match_check_6 = False  #696 (line in Coconut source)

        if not _coconut_match_check_6:  #703 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #703 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #703 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #703 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #703 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_57, Generalizable):  #703 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_57  #703 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_58  #703 (line in Coconut source)
                    if not _coconut_match_kwargs:  #703 (line in Coconut source)
                        _coconut_match_check_6 = True  #703 (line in Coconut source)
            if _coconut_match_check_6:  #703 (line in Coconut source)
                m = _coconut_match_set_name_m  #703 (line in Coconut source)
                func = _coconut_match_set_name_func  #703 (line in Coconut source)

                return _coconut_tail_call_of(m.__bind__)(func)  #703 (line in Coconut source)


        if not _coconut_match_check_6:  #705 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #705 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #705 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #705 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #705 (line in Coconut source)
                if (defines)(_coconut_match_temp_59, "__bind__"):  #705 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_59  #705 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_60  #705 (line in Coconut source)
                    if not _coconut_match_kwargs:  #705 (line in Coconut source)
                        _coconut_match_check_6 = True  #705 (line in Coconut source)
            if _coconut_match_check_6:  #705 (line in Coconut source)
                m = _coconut_match_set_name_m  #705 (line in Coconut source)
                func = _coconut_match_set_name_func  #705 (line in Coconut source)

                return _coconut_tail_call_of(method(m, "__bind__"))(_resolving(func, m))  #705 (line in Coconut source)

        if not _coconut_match_check_6:  #706 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #706 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #706 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #706 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #706 (line in Coconut source)
                if (defines)(_coconut_match_temp_61, "__join__"):  #706 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_61  #706 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_62  #706 (line in Coconut source)
                    if not _coconut_match_kwargs:  #706 (line in Coconut source)
                        _coconut_match_check_6 = True  #706 (line in Coconut source)
            if _coconut_match_check_6:  #706 (line in Coconut source)
                m = _coconut_match_set_name_m  #706 (line in Coconut source)
                func = _coconut_match_set_name_func  #706 (line in Coconut source)

                return _coconut_tail_call_of(method(  #706 (line in Coconut source)
                    fmap(_resolving(func, m), m), "__join__")  #707 (line in Coconut source)
                    )()  #708 (line in Coconut source)

        if not _coconut_match_check_6:  #709 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #709 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #709 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #709 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #709 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_63):  #709 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_63  #709 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_64  #709 (line in Coconut source)
                    if not _coconut_match_kwargs:  #709 (line in Coconut source)
                        _coconut_match_check_6 = True  #709 (line in Coconut source)
            if _coconut_match_check_6:  #709 (line in Coconut source)
                m = _coconut_match_set_name_m  #709 (line in Coconut source)
                func = _coconut_match_set_name_func  #709 (line in Coconut source)

                return _coconut_tail_call_of(m.and_then)(_resolving(func, m))  #709 (line in Coconut source)

        if not _coconut_match_check_6:  #710 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #710 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #710 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #710 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #710 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_65):  #710 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_65  #710 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_66  #710 (line in Coconut source)
                    if not _coconut_match_kwargs:  #710 (line in Coconut source)
                        _coconut_match_check_6 = True  #710 (line in Coconut source)
            if _coconut_match_check_6:  #710 (line in Coconut source)
                m = _coconut_match_set_name_m  #710 (line in Coconut source)
                func = _coconut_match_set_name_func  #710 (line in Coconut source)

                return lambda r: func(m(r))(r)  #710 (line in Coconut source)

        if not _coconut_match_check_6:  #711 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #711 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #711 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #711 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #711 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_67, _Iterator):  #711 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_67  #711 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_68  #711 (line in Coconut source)
                    if not _coconut_match_kwargs:  #711 (line in Coconut source)
                        _coconut_match_check_6 = True  #711 (line in Coconut source)
            if _coconut_match_check_6:  #711 (line in Coconut source)
                m = _coconut_match_set_name_m  #711 (line in Coconut source)
                func = _coconut_match_set_name_func  #711 (line in Coconut source)

                return _coconut_tail_call_of(_flat_items)(m, func)  #711 (line in Coconut source)

        if not _coconut_match_check_6:  #712 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #712 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #712 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #712 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #712 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_69, _Iterable):  #712 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_69  #712 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_70  #712 (line in Coconut source)
                    if not _coconut_match_kwargs:  #712 (line in Coconut source)
                        _coconut_match_check_6 = True  #712 (line in Coconut source)
            if _coconut_match_check_6:  #712 (line in Coconut source)
                m = _coconut_match_set_name_m  #712 (line in Coconut source)
                func = _coconut_match_set_name_func  #712 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(m, _flat_items(m, func))  #712 (line in Coconut source)

        if not _coconut_match_check_6:  #713 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #713 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #713 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #713 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #713 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_71  #713 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_72  #713 (line in Coconut source)
                if not _coconut_match_kwargs:  #713 (line in Coconut source)
                    _coconut_match_check_6 = True  #713 (line in Coconut source)
            if _coconut_match_check_6:  #713 (line in Coconut source)
                m = _coconut_match_set_name_m  #713 (line in Coconut source)
                func = _coconut_match_set_name_func  #713 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Monad", m)  #713 (line in Coconut source)



        if _coconut_match_check_6 is False:  #684 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bind[A, B, R, F]', _coconut_match_args, _coconut_match_kwargs)  #684 (line in Coconut source)




@_coconut_tco  #716 (line in Coconut source)
def bindFrom(func: T.Any, m: T.Any) -> T.Any:  #716 (line in Coconut source)
    """
    bindFrom :: Monad m => (a -> m b) -> m a -> m b
    bindFrom = (=<<)
    """  #720 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, func)  #721 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindFrom)  #716 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #724 (line in Coconut source)

@_coconut_tco  #728 (line in Coconut source)
def seqM(m1: T.Any, m2: _coconut_typevar_M_0) -> _coconut_typevar_M_0:  #724 (line in Coconut source)
    """
    seqM :: Monad m => m a -> m b -> m b
    seqM = (>>)
    """  #728 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda _: m2))  #729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqM)  #724 (line in Coconut source)


@_coconut_tco  #732 (line in Coconut source)
def join(mm: T.Any) -> T.Any:  #732 (line in Coconut source)
    """
    join :: Monad m => m (m a) -> m a
    -- join is overridden by the __join__ method, if there is one,
    --  and is otherwise bind(mm, id)
    """  #737 (line in Coconut source)
    if (defines)(mm, "__join__") and not (defines)(mm, "__bind__"):  #740 (line in Coconut source)
        return _coconut_tail_call_of(method(mm, "__join__"))()  #739 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mm, ident)  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #732 (line in Coconut source)


def kleisli(f: T.Any, g: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #745 (line in Coconut source)
    """
    kleisli :: Monad m => (a -> m b) -> (b -> m c) -> a -> m c
    kleisli = (>=>)
    """  #749 (line in Coconut source)
    return lambda *args, **kwargs: (bind)(f(*args, **kwargs), g)  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisli)  #745 (line in Coconut source)


@_coconut_tco  #753 (line in Coconut source)
def kleisliFrom(g: T.Any, f: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #753 (line in Coconut source)
    """
    kleisliFrom :: Monad m => (b -> m c) -> (a -> m b) -> a -> m c
    kleisliFrom = (<=<)
    """  #757 (line in Coconut source)
    return _coconut_tail_call_of(kleisli)(f, g)  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisliFrom)  #753 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #761 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #761 (line in Coconut source)

@_coconut_tco  #764 (line in Coconut source)
def liftM(func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_B_5], m: T.Any) -> T.Any:  #761 (line in Coconut source)
    """
    liftM :: Monad m => (a1 -> r) -> m a1 -> m r
    """  #764 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda x: pure(func(x))))  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM)  #761 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #768 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #768 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #768 (line in Coconut source)

@_coconut_tco  #771 (line in Coconut source)
def liftM2(func: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_B_6], _coconut_typevar_C_2], m1: T.Any, m2: T.Any) -> T.Any:  #768 (line in Coconut source)
    """
    liftM2 :: Monad m => (a1 -> a2 -> r) -> m a1 -> m a2 -> m r
    """  #771 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda x: (bind)(m2, (lambda y: pure(func(x, y))))))  #772 (line in Coconut source)


# Semigroup and Monoid:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM2)  #768 (line in Coconut source)


if TYPE_CHECKING:  #778 (line in Coconut source)
    @_coconut_tco  #778 (line in Coconut source)
    def _mappend(x: T.Any, y: T.Any) -> T.Any:  #778 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #778 (line in Coconut source)

        _coconut_case_x_2 = x  #781 (line in Coconut source)
        _coconut_case_y_0 = y  #781 (line in Coconut source)
        if (defines)(_coconut_case_x_2, "__mappend__"):  #781 (line in Coconut source)
            return method(_coconut_case_x_2, "__mappend__")(_coconut_case_y_0)  #781 (line in Coconut source)
        _coconut_case_instance_32 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #782 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_32):  #782 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #782 (line in Coconut source)
            return ByType("mappend", lambda example: mappend((asTypeOf)(_coconut_case_x_3, example), (asTypeOf)(y, example)))  #783 (line in Coconut source)
        if x is None:  #784 (line in Coconut source)
            return None  #784 (line in Coconut source)
        _coconut_case_item_25 = x  #785 (line in Coconut source)
        if _coconut.bool():  #785 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #785 (line in Coconut source)
            _coconut_case_y_1 = y  #785 (line in Coconut source)
            if len(_coconut_case_x_4) == len(_coconut_case_y_1):  #785 (line in Coconut source)
                return tuple(  #785 (line in Coconut source)
                    (mappend(a, b) for a, b in zip(_coconut_case_x_4, _coconut_case_y_1)))  #786 (line in Coconut source)
        _coconut_case_item_26 = x  #788 (line in Coconut source)
        if _coconut.bool():  #788 (line in Coconut source)
            raise TypeError("mappend: tuples must have the same length")  #789 (line in Coconut source)
        _coconut_case_item_27 = x  #790 (line in Coconut source)
        if _coconut.bool():  #790 (line in Coconut source)
            raise TypeError(  #791 (line in Coconut source)
                "numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #792 (line in Coconut source)
        _coconut_case_item_28 = x  #794 (line in Coconut source)
        if _coconut.bool():  #794 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #794 (line in Coconut source)
            return _coconut_case_x_5 + y  #794 (line in Coconut source)
        _coconut_case_item_29 = x  #795 (line in Coconut source)
        if _coconut.bool():  #795 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #795 (line in Coconut source)
            return _coconut_case_x_6 | y  #795 (line in Coconut source)
        _coconut_case_instance_33 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #796 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_33):  #796 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #796 (line in Coconut source)
            return rebuild(_coconut_case_x_7, (flatten)(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: y.items(), lambda: _coconut_case_x_7.items()))))  #796 (line in Coconut source)
        _coconut_case_item_30 = x  #797 (line in Coconut source)
        if _coconut.bool():  #797 (line in Coconut source)
            f = _coconut_sentinel  #797 (line in Coconut source)
            g = y  #797 (line in Coconut source)
            return lambda *args, **kwargs: mappend(  #797 (line in Coconut source)
                f(*args, **kwargs), g(*args, **kwargs))  #798 (line in Coconut source)
        _coconut_case_instance_34 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #800 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_34):  #800 (line in Coconut source)
            _coconut_case_x_8 = _coconut_sentinel  #800 (line in Coconut source)
            return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_case_x_8), _coconut_eager_thunk(lambda: y))))  #800 (line in Coconut source)
        # (only a data type with any number of fields, data Xs(*xs), is a list of them)
        _coconut_case_item_31 = x  #802 (line in Coconut source)
        if _coconut.bool():  #803 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #802 (line in Coconut source)
            return (safe_call(  #803 (line in Coconut source)
                _coconut_implicit_lambda(lambda _=None:  #805 (line in Coconut source)
                rebuild(_coconut_case_x_9, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_case_x_9), _coconut_eager_thunk(lambda: y)))))))  #803 (line in Coconut source)
                .expect_error(TypeError)  #804 (line in Coconut source)
                .result_or_else(lambda _: noInstance("Semigroup", _coconut_case_x_9)))  #805 (line in Coconut source)
        _coconut_case_instance_35 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #807 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_35):  #807 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #807 (line in Coconut source)
            return rebuild(_coconut_case_x_10, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_case_x_10), _coconut_eager_thunk(lambda: y)))))  #807 (line in Coconut source)
        _coconut_case_x_11 = _coconut_sentinel  #808 (line in Coconut source)
        return noInstance("Semigroup", _coconut_case_x_11)  #808 (line in Coconut source)


else:  #778 (line in Coconut source)
    @_coconut_tco  #778 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #778 (line in Coconut source)
    def _mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #778 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #778 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #778 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #778 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #778 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #778 (line in Coconut source)
        if not _coconut_match_check_7:  #781 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #781 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #781 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #781 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #781 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_73  #781 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_74  #781 (line in Coconut source)
                if not _coconut_match_kwargs:  #781 (line in Coconut source)
                    _coconut_match_check_7 = True  #781 (line in Coconut source)
            if _coconut_match_check_7:  #781 (line in Coconut source)
                x = _coconut_match_set_name_x  #781 (line in Coconut source)
                y = _coconut_match_set_name_y  #781 (line in Coconut source)
                if (defines)(x, "__mappend__"):  #781 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__mappend__"))(y)  #781 (line in Coconut source)
                else:  #781 (line in Coconut source)
                    _coconut_match_check_7 = False  #781 (line in Coconut source)

        if not _coconut_match_check_7:  #782 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #782 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #782 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #782 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #782 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_75, Polymorphic):  #782 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_75  #782 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_76  #782 (line in Coconut source)
                    if not _coconut_match_kwargs:  #782 (line in Coconut source)
                        _coconut_match_check_7 = True  #782 (line in Coconut source)
            if _coconut_match_check_7:  #782 (line in Coconut source)
                x = _coconut_match_set_name_x  #782 (line in Coconut source)
                y = _coconut_match_set_name_y  #782 (line in Coconut source)

                return ByType("mappend", lambda example: mappend((asTypeOf)(x, example), (asTypeOf)(y, example)))  #783 (line in Coconut source)

        if not _coconut_match_check_7:  #784 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #784 (line in Coconut source)
            if _coconut_match_args_len == 2:  #784 (line in Coconut source)
                if _coconut_match_args[0] is None:  #784 (line in Coconut source)
                    if not _coconut_match_kwargs:  #784 (line in Coconut source)
                        _coconut_match_check_7 = True  #784 (line in Coconut source)
            if _coconut_match_check_7:  #784 (line in Coconut source)

                return None  #784 (line in Coconut source)

        if not _coconut_match_check_7:  #785 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #785 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #785 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #785 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #785 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_77):  #785 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_77  #785 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_78  #785 (line in Coconut source)
                    if not _coconut_match_kwargs:  #785 (line in Coconut source)
                        _coconut_match_check_7 = True  #785 (line in Coconut source)
            if _coconut_match_check_7:  #785 (line in Coconut source)
                x = _coconut_match_set_name_x  #785 (line in Coconut source)
                y = _coconut_match_set_name_y  #785 (line in Coconut source)
                if len(x) == len(y):  #785 (line in Coconut source)

                    return tuple(  #785 (line in Coconut source)
                        (mappend(a, b) for a, b in zip(x, y)))  #786 (line in Coconut source)
                else:  #785 (line in Coconut source)
                    _coconut_match_check_7 = False  #785 (line in Coconut source)

        if not _coconut_match_check_7:  #788 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #788 (line in Coconut source)
            if _coconut_match_args_len == 2:  #788 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_args[0]):  #788 (line in Coconut source)
                    if not _coconut_match_kwargs:  #788 (line in Coconut source)
                        _coconut_match_check_7 = True  #788 (line in Coconut source)
            if _coconut_match_check_7:  #788 (line in Coconut source)

                raise TypeError("mappend: tuples must have the same length")  #789 (line in Coconut source)

        if not _coconut_match_check_7:  #790 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #790 (line in Coconut source)
            if _coconut_match_args_len == 2:  #790 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (bool, int, float, complex)):  #790 (line in Coconut source)
                    if not _coconut_match_kwargs:  #790 (line in Coconut source)
                        _coconut_match_check_7 = True  #790 (line in Coconut source)
            if _coconut_match_check_7:  #790 (line in Coconut source)

                raise TypeError(  #791 (line in Coconut source)
                    "numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #792 (line in Coconut source)

        if not _coconut_match_check_7:  #794 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #794 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #794 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #794 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #794 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_79, (str, bytes, list)):  #794 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_79  #794 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_80  #794 (line in Coconut source)
                    if not _coconut_match_kwargs:  #794 (line in Coconut source)
                        _coconut_match_check_7 = True  #794 (line in Coconut source)
            if _coconut_match_check_7:  #794 (line in Coconut source)
                x = _coconut_match_set_name_x  #794 (line in Coconut source)
                y = _coconut_match_set_name_y  #794 (line in Coconut source)

                return x + y  #794 (line in Coconut source)

        if not _coconut_match_check_7:  #795 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #795 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #795 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #795 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #795 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_81, (set, frozenset)):  #795 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_81  #795 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_82  #795 (line in Coconut source)
                    if not _coconut_match_kwargs:  #795 (line in Coconut source)
                        _coconut_match_check_7 = True  #795 (line in Coconut source)
            if _coconut_match_check_7:  #795 (line in Coconut source)
                x = _coconut_match_set_name_x  #795 (line in Coconut source)
                y = _coconut_match_set_name_y  #795 (line in Coconut source)

                return x | y  #795 (line in Coconut source)

        if not _coconut_match_check_7:  #796 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #796 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #796 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #796 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #796 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_83, _Mapping):  #796 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_83  #796 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_84  #796 (line in Coconut source)
                    if not _coconut_match_kwargs:  #796 (line in Coconut source)
                        _coconut_match_check_7 = True  #796 (line in Coconut source)
            if _coconut_match_check_7:  #796 (line in Coconut source)
                x = _coconut_match_set_name_x  #796 (line in Coconut source)
                y = _coconut_match_set_name_y  #796 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, (flatten)(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: y.items(), lambda: x.items()))))  #796 (line in Coconut source)

        if not _coconut_match_check_7:  #797 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #797 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #797 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #797 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #797 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_85):  #797 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_85  #797 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_86  #797 (line in Coconut source)
                    if not _coconut_match_kwargs:  #797 (line in Coconut source)
                        _coconut_match_check_7 = True  #797 (line in Coconut source)
            if _coconut_match_check_7:  #797 (line in Coconut source)
                f = _coconut_match_set_name_f  #797 (line in Coconut source)
                g = _coconut_match_set_name_g  #797 (line in Coconut source)

                return lambda *args, **kwargs: mappend(  #797 (line in Coconut source)
                    f(*args, **kwargs), g(*args, **kwargs))  #798 (line in Coconut source)

        if not _coconut_match_check_7:  #800 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #800 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #800 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #800 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #800 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_87, _Iterator):  #800 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_87  #800 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_88  #800 (line in Coconut source)
                    if not _coconut_match_kwargs:  #800 (line in Coconut source)
                        _coconut_match_check_7 = True  #800 (line in Coconut source)
            if _coconut_match_check_7:  #800 (line in Coconut source)
                x = _coconut_match_set_name_x  #800 (line in Coconut source)
                y = _coconut_match_set_name_y  #800 (line in Coconut source)

                return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #800 (line in Coconut source)


        if not _coconut_match_check_7:  #802 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #802 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #802 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #802 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #802 (line in Coconut source)
                if (_is_data)(_coconut_match_temp_89):  #802 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_89  #802 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_90  #802 (line in Coconut source)
                    if not _coconut_match_kwargs:  #802 (line in Coconut source)
                        _coconut_match_check_7 = True  #802 (line in Coconut source)
            if _coconut_match_check_7:  #802 (line in Coconut source)
                x = _coconut_match_set_name_x  #802 (line in Coconut source)
                y = _coconut_match_set_name_y  #802 (line in Coconut source)

                return _coconut_tail_call_of(safe_call(  #803 (line in Coconut source)
                    _coconut_implicit_lambda(lambda _=None:  #805 (line in Coconut source)
                    rebuild(x, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))))  #803 (line in Coconut source)
                    .expect_error(TypeError)  #804 (line in Coconut source)
                    .result_or_else)(lambda _: noInstance("Semigroup", x))  #805 (line in Coconut source)

        if not _coconut_match_check_7:  #807 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #807 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #807 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #807 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #807 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_91, _Iterable):  #807 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_91  #807 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_92  #807 (line in Coconut source)
                    if not _coconut_match_kwargs:  #807 (line in Coconut source)
                        _coconut_match_check_7 = True  #807 (line in Coconut source)
            if _coconut_match_check_7:  #807 (line in Coconut source)
                x = _coconut_match_set_name_x  #807 (line in Coconut source)
                y = _coconut_match_set_name_y  #807 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #807 (line in Coconut source)

        if not _coconut_match_check_7:  #808 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #808 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #808 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #808 (line in Coconut source)
                if not _coconut_match_kwargs:  #808 (line in Coconut source)
                    _coconut_match_check_7 = True  #808 (line in Coconut source)
            if _coconut_match_check_7:  #808 (line in Coconut source)
                x = _coconut_match_set_name_x  #808 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Semigroup", x)  #808 (line in Coconut source)



        if _coconut_match_check_7 is False:  #778 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mappend', _coconut_match_args, _coconut_match_kwargs)  #778 (line in Coconut source)




if TYPE_CHECKING:  #811 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #811 (line in Coconut source)
    def mappend(x: _coconut_typevar_A_10, y: _coconut_typevar_A_10) -> _coconut_typevar_A_10:  #811 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #811 (line in Coconut source)

        if _coconut.isinstance(x, Mempty):  #821 (line in Coconut source)
            return y  #821 (line in Coconut source)
        if _coconut.isinstance(y, Mempty):  #822 (line in Coconut source)
            return x  #822 (line in Coconut source)
        return (lambda rx: _mappend(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #823 (line in Coconut source)


else:  #811 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #811 (line in Coconut source)
    def mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #811 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #811 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #811 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #811 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #811 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #811 (line in Coconut source)
        if not _coconut_match_check_8:  #821 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #821 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #821 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0]  #821 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #821 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_93, Mempty):  #821 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_data_fields(_coconut_match_temp_93, Mempty, 'Mempty', 0)  #821 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_94  #821 (line in Coconut source)
                    if _coconut_match_temp_95 is not None:  #821 (line in Coconut source)
                        if not _coconut_match_kwargs:  #821 (line in Coconut source)
                            _coconut_match_check_8 = True  #821 (line in Coconut source)
            if _coconut_match_check_8:  #821 (line in Coconut source)
                y = _coconut_match_set_name_y  #821 (line in Coconut source)

                return y  #821 (line in Coconut source)

        if not _coconut_match_check_8:  #822 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #822 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #822 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #822 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1]  #822 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_96, Mempty):  #822 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_data_fields(_coconut_match_temp_96, Mempty, 'Mempty', 0)  #822 (line in Coconut source)
                    if _coconut_match_temp_97 is not None:  #822 (line in Coconut source)
                        if not _coconut_match_kwargs:  #822 (line in Coconut source)
                            _coconut_match_check_8 = True  #822 (line in Coconut source)
            if _coconut_match_check_8:  #822 (line in Coconut source)
                x = _coconut_match_set_name_x  #822 (line in Coconut source)

                return x  #822 (line in Coconut source)

        if not _coconut_match_check_8:  #823 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #823 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #823 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #823 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #823 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_98  #823 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_99  #823 (line in Coconut source)
                if not _coconut_match_kwargs:  #823 (line in Coconut source)
                    _coconut_match_check_8 = True  #823 (line in Coconut source)
            if _coconut_match_check_8:  #823 (line in Coconut source)
                x = _coconut_match_set_name_x  #823 (line in Coconut source)
                y = _coconut_match_set_name_y  #823 (line in Coconut source)

                return (lambda rx: _mappend(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #823 (line in Coconut source)



        if _coconut_match_check_8 is False:  #811 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mappend[A]', _coconut_match_args, _coconut_match_kwargs)  #811 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #826 (line in Coconut source)

def mconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #826 (line in Coconut source)
    """
    mconcat :: Monoid a => [a] -> a
    """  #829 (line in Coconut source)
    return (reduce)(lambda acc, x: mappend(x, acc), reversed(tuple(xs)), mempty)  #830 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #826 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #833 (line in Coconut source)

def sconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> _coconut_typevar_A_12:  #833 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #836 (line in Coconut source)
    return reduce(mappend, xs)  #837 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #833 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #840 (line in Coconut source)

@_coconut_tco  #845 (line in Coconut source)
def stimes(n: int, x: _coconut_typevar_A_13) -> _coconut_typevar_A_13:  #840 (line in Coconut source)
    """
    stimes :: (Integral b, Semigroup a) => b -> a -> a
    -- overridden by the __stimes__ method, for types where any n makes sense (such as groups)
    --  or that have a faster way
    """  #845 (line in Coconut source)
    if (defines)(x, "__stimes__"):  #846 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__stimes__"))(n)  #847 (line in Coconut source)
    if n <= 0:  #848 (line in Coconut source)
        raise ValueError("stimes: positive multiplier expected")  #849 (line in Coconut source)
    return _coconut_tail_call_of((sconcat))((x,) * n)  #850 (line in Coconut source)


# Alternative and MonadPlus:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimes)  #840 (line in Coconut source)


if TYPE_CHECKING:  #856 (line in Coconut source)
    @_coconut_tco  #856 (line in Coconut source)
    def _alt(x: T.Any, y: T.Any) -> T.Any:  #856 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #856 (line in Coconut source)

        _coconut_case_x_12 = x  #859 (line in Coconut source)
        _coconut_case_y_2 = y  #859 (line in Coconut source)
        if (defines)(_coconut_case_x_12, "__alt__"):  #859 (line in Coconut source)
            return method(_coconut_case_x_12, "__alt__")(_coconut_case_y_2)  #859 (line in Coconut source)
        _coconut_case_item_32 = x  #860 (line in Coconut source)
        if _coconut.bool():  #860 (line in Coconut source)
            return y  #860 (line in Coconut source)
        # a monad transformer that has no instance of its own uses the inner monad's
        _coconut_case_x_13 = _coconut_sentinel  #862 (line in Coconut source)
        _coconut_case_y_3 = y  #862 (line in Coconut source)
        if (defines)(_coconut_case_x_13, "__controlT__"):  #862 (line in Coconut source)
            return method(_coconut_case_x_13, "__controlT__")(  #862 (line in Coconut source)
                lambda run: (alt)(run(_coconut_case_x_13), run(_coconut_case_y_3)))  #863 (line in Coconut source)
        _coconut_case_instance_36 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #865 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_36):  #865 (line in Coconut source)
            _coconut_case_x_14 = _coconut_sentinel  #865 (line in Coconut source)
            return ByType(  #865 (line in Coconut source)
                "<|>", lambda example: alt((asTypeOf)(_coconut_case_x_14, example), (asTypeOf)(y, example)))  #866 (line in Coconut source)
        _coconut_case_item_33 = x  #868 (line in Coconut source)
        if _coconut.bool():  #868 (line in Coconut source)
            _coconut_case_x_15 = _coconut_sentinel  #868 (line in Coconut source)
            return _coconut_case_x_15 + y  #868 (line in Coconut source)
        _coconut_case_instance_37 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #869 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_37):  #869 (line in Coconut source)
            _coconut_case_x_16 = _coconut_sentinel  #869 (line in Coconut source)
            return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_case_x_16), _coconut_eager_thunk(lambda: y))))  #869 (line in Coconut source)
        _coconut_case_instance_38 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #870 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_38):  #870 (line in Coconut source)
            _coconut_case_x_17 = _coconut_sentinel  #870 (line in Coconut source)
            return rebuild(_coconut_case_x_17, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_case_x_17), _coconut_eager_thunk(lambda: y)))))  #870 (line in Coconut source)
        _coconut_case_x_18 = _coconut_sentinel  #871 (line in Coconut source)
        return noInstance("Alternative", _coconut_case_x_18)  #871 (line in Coconut source)


else:  #856 (line in Coconut source)
    @_coconut_tco  #856 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #856 (line in Coconut source)
    def _alt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #856 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #856 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #856 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #856 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #856 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #856 (line in Coconut source)
        if not _coconut_match_check_9:  #859 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #859 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #859 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #859 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #859 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_100  #859 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_101  #859 (line in Coconut source)
                if not _coconut_match_kwargs:  #859 (line in Coconut source)
                    _coconut_match_check_9 = True  #859 (line in Coconut source)
            if _coconut_match_check_9:  #859 (line in Coconut source)
                x = _coconut_match_set_name_x  #859 (line in Coconut source)
                y = _coconut_match_set_name_y  #859 (line in Coconut source)
                if (defines)(x, "__alt__"):  #859 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__alt__"))(y)  #859 (line in Coconut source)
                else:  #859 (line in Coconut source)
                    _coconut_match_check_9 = False  #859 (line in Coconut source)

        if not _coconut_match_check_9:  #860 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #860 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #860 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (Fail, Empty)):  #860 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #860 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_102  #860 (line in Coconut source)
                    if not _coconut_match_kwargs:  #860 (line in Coconut source)
                        _coconut_match_check_9 = True  #860 (line in Coconut source)
            if _coconut_match_check_9:  #860 (line in Coconut source)
                y = _coconut_match_set_name_y  #860 (line in Coconut source)

                return y  #860 (line in Coconut source)


        if not _coconut_match_check_9:  #862 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #862 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #862 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #862 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #862 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_103  #862 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_104  #862 (line in Coconut source)
                if not _coconut_match_kwargs:  #862 (line in Coconut source)
                    _coconut_match_check_9 = True  #862 (line in Coconut source)
            if _coconut_match_check_9:  #862 (line in Coconut source)
                x = _coconut_match_set_name_x  #862 (line in Coconut source)
                y = _coconut_match_set_name_y  #862 (line in Coconut source)
                if (defines)(x, "__controlT__"):  #862 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__controlT__"))(  #862 (line in Coconut source)
                        lambda run: (alt)(run(x), run(y)))  #863 (line in Coconut source)
                else:  #862 (line in Coconut source)
                    _coconut_match_check_9 = False  #862 (line in Coconut source)

        if not _coconut_match_check_9:  #865 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #865 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #865 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #865 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #865 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_105, Polymorphic):  #865 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_105  #865 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_106  #865 (line in Coconut source)
                    if not _coconut_match_kwargs:  #865 (line in Coconut source)
                        _coconut_match_check_9 = True  #865 (line in Coconut source)
            if _coconut_match_check_9:  #865 (line in Coconut source)
                x = _coconut_match_set_name_x  #865 (line in Coconut source)
                y = _coconut_match_set_name_y  #865 (line in Coconut source)

                return ByType(  #865 (line in Coconut source)
                    "<|>", lambda example: alt((asTypeOf)(x, example), (asTypeOf)(y, example)))  #866 (line in Coconut source)

        if not _coconut_match_check_9:  #868 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #868 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #868 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #868 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #868 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_107, (str, bytes, list, tuple)):  #868 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_107  #868 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_108  #868 (line in Coconut source)
                    if not _coconut_match_kwargs:  #868 (line in Coconut source)
                        _coconut_match_check_9 = True  #868 (line in Coconut source)
            if _coconut_match_check_9:  #868 (line in Coconut source)
                x = _coconut_match_set_name_x  #868 (line in Coconut source)
                y = _coconut_match_set_name_y  #868 (line in Coconut source)

                return x + y  #868 (line in Coconut source)

        if not _coconut_match_check_9:  #869 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #869 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #869 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #869 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #869 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_109, _Iterator):  #869 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_109  #869 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_110  #869 (line in Coconut source)
                    if not _coconut_match_kwargs:  #869 (line in Coconut source)
                        _coconut_match_check_9 = True  #869 (line in Coconut source)
            if _coconut_match_check_9:  #869 (line in Coconut source)
                x = _coconut_match_set_name_x  #869 (line in Coconut source)
                y = _coconut_match_set_name_y  #869 (line in Coconut source)

                return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #869 (line in Coconut source)

        if not _coconut_match_check_9:  #870 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #870 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #870 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #870 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #870 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_111, _Iterable):  #870 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_111  #870 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_112  #870 (line in Coconut source)
                    if not _coconut_match_kwargs:  #870 (line in Coconut source)
                        _coconut_match_check_9 = True  #870 (line in Coconut source)
            if _coconut_match_check_9:  #870 (line in Coconut source)
                x = _coconut_match_set_name_x  #870 (line in Coconut source)
                y = _coconut_match_set_name_y  #870 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #870 (line in Coconut source)

        if not _coconut_match_check_9:  #871 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #871 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #871 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #871 (line in Coconut source)
                if not _coconut_match_kwargs:  #871 (line in Coconut source)
                    _coconut_match_check_9 = True  #871 (line in Coconut source)
            if _coconut_match_check_9:  #871 (line in Coconut source)
                x = _coconut_match_set_name_x  #871 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Alternative", x)  #871 (line in Coconut source)



        if _coconut_match_check_9 is False:  #856 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alt', _coconut_match_args, _coconut_match_kwargs)  #856 (line in Coconut source)




if TYPE_CHECKING:  #874 (line in Coconut source)
    @_coconut_tco  #874 (line in Coconut source)
    def alt(x: T.Any, y: T.Any) -> T.Any:  #874 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #874 (line in Coconut source)

        if _coconut.isinstance(x, Empty):  #882 (line in Coconut source)
            return y  #882 (line in Coconut source)
        if _coconut.isinstance(y, Empty):  #883 (line in Coconut source)
            return x  #883 (line in Coconut source)
        _coconut_case_item_34 = x  #884 (line in Coconut source)
        _coconut_case_instance_39 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #884 (line in Coconut source)
        if _coconut.bool():  #887 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_34, _coconut_case_instance_39)  #887 (line in Coconut source)
            _coconut_case_x_19 = _coconut_case_item_34  #887 (line in Coconut source)
            _coconut_case_y_4 = y  #887 (line in Coconut source)
            if (defines)(_coconut_case_x_19, "__alt__"):  #887 (line in Coconut source)
                return method(_coconut_case_x_19, "__alt__")(_coconut_case_y_4)  #888 (line in Coconut source)
        _coconut_case_instance_40 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #889 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_40):  #889 (line in Coconut source)
            _coconut_case_x_20 = _coconut_sentinel  #889 (line in Coconut source)
            return (alt)(_coconut_case_x_20.generalize(), y)  #889 (line in Coconut source)
        _coconut_case_item_35 = x  #890 (line in Coconut source)
        _coconut_case_instance_41 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #890 (line in Coconut source)
        _coconut_case_item_36 = y  #890 (line in Coconut source)
        _coconut_case_instance_42 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #890 (line in Coconut source)
        if _coconut.bool():  #893 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_35, _coconut_case_instance_41)  #893 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_36, _coconut_case_instance_42)  #893 (line in Coconut source)
            _coconut_case_x_21 = _coconut_case_item_35  #893 (line in Coconut source)
            _coconut_case_y_5 = _coconut_case_item_36  #893 (line in Coconut source)
            if not ((defines)(_coconut_case_y_5, "__alt__") and (isinstance)(_coconut_case_x_21, (Pure, Fail))):  #893 (line in Coconut source)
                return (alt)(_coconut_case_x_21, _coconut_case_y_5.generalize())  #894 (line in Coconut source)
        _coconut_case_x_22 = _coconut_case_y_6 = _coconut_sentinel  #895 (line in Coconut source)
        return (lambda rx: _alt(rx, (asTypeOf)(_coconut_case_y_6, rx)))(((asTypeOf)(_coconut_case_x_22, _coconut_case_y_6)))  #895 (line in Coconut source)


else:  #874 (line in Coconut source)
    @_coconut_tco  #874 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #874 (line in Coconut source)
    def alt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #874 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #874 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #874 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #874 (line in Coconut source)
        while True:  #874 (line in Coconut source)

            _coconut_match_check_10 = False  # type: _coconut.bool  #874 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #874 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #874 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #874 (line in Coconut source)
            if not _coconut_match_check_10:  #882 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #882 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #882 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[0]  #882 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #882 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_113, Empty):  #882 (line in Coconut source)
                        _coconut_match_temp_115 = _coconut_match_data_fields(_coconut_match_temp_113, Empty, 'Empty', 0)  #882 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_114  #882 (line in Coconut source)
                        if _coconut_match_temp_115 is not None:  #882 (line in Coconut source)
                            if not _coconut_match_kwargs:  #882 (line in Coconut source)
                                _coconut_match_check_10 = True  #882 (line in Coconut source)
                if _coconut_match_check_10:  #882 (line in Coconut source)
                    y = _coconut_match_set_name_y  #882 (line in Coconut source)

                    return y  #882 (line in Coconut source)

            if not _coconut_match_check_10:  #883 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #883 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #883 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #883 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_args[1]  #883 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_116, Empty):  #883 (line in Coconut source)
                        _coconut_match_temp_117 = _coconut_match_data_fields(_coconut_match_temp_116, Empty, 'Empty', 0)  #883 (line in Coconut source)
                        if _coconut_match_temp_117 is not None:  #883 (line in Coconut source)
                            if not _coconut_match_kwargs:  #883 (line in Coconut source)
                                _coconut_match_check_10 = True  #883 (line in Coconut source)
                if _coconut_match_check_10:  #883 (line in Coconut source)
                    x = _coconut_match_set_name_x  #883 (line in Coconut source)

                    return x  #883 (line in Coconut source)

            if not _coconut_match_check_10:  #884 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #884 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #884 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #884 (line in Coconut source)
                    _coconut_match_temp_119 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #884 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_118, Generalizable):  #884 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_118  #884 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_119  #884 (line in Coconut source)
                        if not _coconut_match_kwargs:  #884 (line in Coconut source)
                            _coconut_match_check_10 = True  #884 (line in Coconut source)
                if _coconut_match_check_10:  #884 (line in Coconut source)
                    x = _coconut_match_set_name_x  #884 (line in Coconut source)
                    y = _coconut_match_set_name_y  #884 (line in Coconut source)
                    if (defines)(x, "__alt__"):  #887 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__alt__"))(y)  #888 (line in Coconut source)
                    else:  #887 (line in Coconut source)
                        _coconut_match_check_10 = False  #884 (line in Coconut source)

            if not _coconut_match_check_10:  #889 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #889 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #889 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #889 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #889 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_120, Generalizable):  #889 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_120  #889 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_121  #889 (line in Coconut source)
                        if not _coconut_match_kwargs:  #889 (line in Coconut source)
                            _coconut_match_check_10 = True  #889 (line in Coconut source)
                if _coconut_match_check_10:  #889 (line in Coconut source)
                    x = _coconut_match_set_name_x  #889 (line in Coconut source)
                    y = _coconut_match_set_name_y  #889 (line in Coconut source)

                    try:  #889 (line in Coconut source)
                        _coconut_tre_check_0 = alt is _coconut_recursive_func_1  #889 (line in Coconut source)
                    except _coconut.NameError:  #889 (line in Coconut source)
                        _coconut_tre_check_0 = False  #889 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #889 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.generalize(), y)  #889 (line in Coconut source)
                        continue  #889 (line in Coconut source)
                    else:  #889 (line in Coconut source)
                        return _coconut_tail_call_of(alt)(x.generalize(), y)  #889 (line in Coconut source)


            if not _coconut_match_check_10:  #890 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #890 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #890 (line in Coconut source)
                    _coconut_match_temp_122 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #890 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #890 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_122, Polymorphic):  #890 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_122  #890 (line in Coconut source)
                        if (isinstance)(_coconut_match_temp_123, Generalizable):  #890 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_123  #890 (line in Coconut source)
                            if not _coconut_match_kwargs:  #890 (line in Coconut source)
                                _coconut_match_check_10 = True  #890 (line in Coconut source)
                if _coconut_match_check_10:  #890 (line in Coconut source)
                    x = _coconut_match_set_name_x  #890 (line in Coconut source)
                    y = _coconut_match_set_name_y  #890 (line in Coconut source)
                    if not ((defines)(y, "__alt__") and (isinstance)(x, (Pure, Fail))):  #893 (line in Coconut source)

                        try:  #894 (line in Coconut source)
                            _coconut_tre_check_0 = alt is _coconut_recursive_func_1  #894 (line in Coconut source)
                        except _coconut.NameError:  #894 (line in Coconut source)
                            _coconut_tre_check_0 = False  #894 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #894 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x,  #890 (line in Coconut source)
                                y.generalize())  #894 (line in Coconut source)
                            continue  #890 (line in Coconut source)
                        else:  #894 (line in Coconut source)
                            return _coconut_tail_call_of(alt)(x, y.generalize())  #894 (line in Coconut source)

                    else:  #893 (line in Coconut source)
                        _coconut_match_check_10 = False  #890 (line in Coconut source)

            if not _coconut_match_check_10:  #895 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #895 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #895 (line in Coconut source)
                    _coconut_match_temp_124 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #895 (line in Coconut source)
                    _coconut_match_temp_125 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #895 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_124  #895 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_125  #895 (line in Coconut source)
                    if not _coconut_match_kwargs:  #895 (line in Coconut source)
                        _coconut_match_check_10 = True  #895 (line in Coconut source)
                if _coconut_match_check_10:  #895 (line in Coconut source)
                    x = _coconut_match_set_name_x  #895 (line in Coconut source)
                    y = _coconut_match_set_name_y  #895 (line in Coconut source)

                    return (lambda rx: _alt(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #895 (line in Coconut source)



            if _coconut_match_check_10 is False:  #874 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def alt', _coconut_match_args, _coconut_match_kwargs)  #874 (line in Coconut source)
            return None  #874 (line in Coconut source)

    _coconut_recursive_func_1 = alt  #874 (line in Coconut source)



mplus = alt  #898 (line in Coconut source)

#: mzero :: MonadPlus m => m a
mzero: T.Any = empty  #901 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #901 (line in Coconut source)


@_coconut_tco  #904 (line in Coconut source)
def guard(cond: bool) -> T.Any:  #904 (line in Coconut source)
    """
    guard :: Alternative f => Bool -> f ()
    """  #907 (line in Coconut source)
    if cond:  #908 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #908 (line in Coconut source)
    return empty  #908 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guard)  #904 (line in Coconut source)


@_coconut_tco  #911 (line in Coconut source)
def optional(xs: T.Any) -> T.Any:  #911 (line in Coconut source)
    """
    import Control.Applicative
    optional :: Alternative f => f a -> f (Maybe a)
    """  #915 (line in Coconut source)
    from prelude.base.types import Just  #916 (line in Coconut source)
    from prelude.base.types import nothing  #916 (line in Coconut source)
    return _coconut_tail_call_of((alt))(fmap(Just, xs), pure(nothing))  #917 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #911 (line in Coconut source)


if TYPE_CHECKING:  #920 (line in Coconut source)
    @_coconut_tco  #920 (line in Coconut source)
    def onwards(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #920 (line in Coconut source)
        """bind, without going a level deeper if there's no action to run."""  #920 (line in Coconut source)

        if _coconut.isinstance(m, Pure):  #923 (line in Coconut source)
            x = m.val  #923 (line in Coconut source)
            return func(x)  #923 (line in Coconut source)
        return (bind)(m, func)  #924 (line in Coconut source)


else:  #920 (line in Coconut source)
    @_coconut_tco  #920 (line in Coconut source)
    @_coconut_match_params('0 m, func', {"m": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #920 (line in Coconut source)
    def onwards(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #920 (line in Coconut source)
        """bind, without going a level deeper if there's no action to run."""  #920 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #920 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #920 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #920 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #920 (line in Coconut source)
        if not _coconut_match_check_11:  #923 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #923 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #923 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[0]  #923 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #923 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_126, Pure):  #923 (line in Coconut source)
                    _coconut_match_temp_128 = _coconut_match_data_fields(_coconut_match_temp_126, Pure, 'Pure', 1)  #923 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_127  #923 (line in Coconut source)
                    if _coconut_match_temp_128 is not None:  #923 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_128[0]  #923 (line in Coconut source)
                        if not _coconut_match_kwargs:  #923 (line in Coconut source)
                            _coconut_match_check_11 = True  #923 (line in Coconut source)
            if _coconut_match_check_11:  #923 (line in Coconut source)
                x = _coconut_match_set_name_x  #923 (line in Coconut source)
                func = _coconut_match_set_name_func  #923 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #923 (line in Coconut source)

        if not _coconut_match_check_11:  #924 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #924 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #924 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #924 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #924 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_129  #924 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_130  #924 (line in Coconut source)
                if not _coconut_match_kwargs:  #924 (line in Coconut source)
                    _coconut_match_check_11 = True  #924 (line in Coconut source)
            if _coconut_match_check_11:  #924 (line in Coconut source)
                m = _coconut_match_set_name_m  #924 (line in Coconut source)
                func = _coconut_match_set_name_func  #924 (line in Coconut source)

                return _coconut_tail_call_of((bind))(m, func)  #924 (line in Coconut source)



        if _coconut_match_check_11 is False:  #920 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def onwards', _coconut_match_args, _coconut_match_kwargs)  #920 (line in Coconut source)




__all__ = [  #927 (line in Coconut source)
    "onwards",  #928 (line in Coconut source)
    "bot",  #929 (line in Coconut source)
    "Monadic",  #930 (line in Coconut source)
    "Polymorphic",  #931 (line in Coconut source)
    "Pure",  #932 (line in Coconut source)
    "Fail",  #933 (line in Coconut source)
    "Mempty",  #934 (line in Coconut source)
    "Empty",  #935 (line in Coconut source)
    "Deferred",  #936 (line in Coconut source)
    "DeferredBind",  #937 (line in Coconut source)
    "Lift",  #938 (line in Coconut source)
    "LiftIO",  #939 (line in Coconut source)
    "lift",  #940 (line in Coconut source)
    "liftIO",  #941 (line in Coconut source)
    "rebuild",  #942 (line in Coconut source)
    "pure_as",  #943 (line in Coconut source)
    "fail_as",  #944 (line in Coconut source)
    "mempty_as",  #945 (line in Coconut source)
    "empty_as",  #946 (line in Coconut source)
    "mempty",  #947 (line in Coconut source)
    "empty",  #948 (line in Coconut source)
    "pure",  #949 (line in Coconut source)
    "return_",  #950 (line in Coconut source)
    "fail",  #951 (line in Coconut source)
    "asTypeOf",  #952 (line in Coconut source)
    "asActionOf",  #953 (line in Coconut source)
    "SupportsFmap",  #954 (line in Coconut source)
    "fmap",  #955 (line in Coconut source)
    "fmapConst",  #956 (line in Coconut source)
    "fmapFlipped",  #957 (line in Coconut source)
    "fmapConstFlipped",  #958 (line in Coconut source)
    "void",  #959 (line in Coconut source)
    "ap",  #960 (line in Coconut source)
    "liftA",  #961 (line in Coconut source)
    "liftA2",  #962 (line in Coconut source)
    "liftA3",  #963 (line in Coconut source)
    "seqAr",  #964 (line in Coconut source)
    "seqAl",  #965 (line in Coconut source)
    "apFlipped",  #966 (line in Coconut source)
    "SupportsBind",  #967 (line in Coconut source)
    "bind",  #968 (line in Coconut source)
    "bindFrom",  #969 (line in Coconut source)
    "seqM",  #970 (line in Coconut source)
    "join",  #971 (line in Coconut source)
    "kleisli",  #972 (line in Coconut source)
    "kleisliFrom",  #973 (line in Coconut source)
    "liftM",  #974 (line in Coconut source)
    "liftM2",  #975 (line in Coconut source)
    "mappend",  #976 (line in Coconut source)
    "mconcat",  #977 (line in Coconut source)
    "sconcat",  #978 (line in Coconut source)
    "stimes",  #979 (line in Coconut source)
    "alt",  #980 (line in Coconut source)
    "mplus",  #981 (line in Coconut source)
    "mzero",  #982 (line in Coconut source)
    "guard",  #983 (line in Coconut source)
    "optional"]  #984 (line in Coconut source)
